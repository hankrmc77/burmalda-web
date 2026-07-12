from flask import Flask, render_template, jsonify, request
import random
import datetime
import os
import json
import anthropic

os.makedirs("logs", exist_ok=True)
LOG_FILE = "logs/burmalda.log"
SURICATA_LOG = "/var/log/suricata/eve.json"

ANTHROPIC_API_KEY = "твой_ключ"
client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def save_log(entry):
    with open(LOG_FILE, "a") as f:
        line = f"{entry['time']} | {entry['ip']} | {entry['status']} | {entry['level']} | fails:{entry['fails']}\n"
        f.write(line)

app = Flask(__name__)

ip_fail_counts = {}
suricata_position = 0

def get_threat_level(fails):
    if fails >= 12:
        return "HIGH"
    elif fails >= 7:
        return "MEDIUM"
    elif fails >= 3:
        return "LOW"
    return "OK"

def read_suricata():
    global suricata_position
    try:
        with open(SURICATA_LOG, "r") as f:
            f.seek(0, 2)
            file_size = f.tell()
            if suricata_position == 0:
                suricata_position = max(0, file_size - 5000)
            f.seek(suricata_position)
            lines = f.readlines()
            suricata_position = f.tell()

            for line in reversed(lines):
                try:
                    event = json.loads(line.strip())
                    event_type = event.get("event_type", "")
                    src_ip = event.get("src_ip", "")

                    if not src_ip or src_ip.startswith("192.168") or src_ip == "127.0.0.1":
                        continue

                    if event_type == "alert":
                        ip_fail_counts[src_ip] = ip_fail_counts.get(src_ip, 0) + 3
                        status = "FAIL"
                    elif event_type in ["dns", "tls", "http", "quic"]:
                        ip_fail_counts[src_ip] = ip_fail_counts.get(src_ip, 0) + 1
                        status = "FAIL"
                    else:
                        continue

                    level = get_threat_level(ip_fail_counts.get(src_ip, 0))
                    ts = datetime.datetime.now().strftime("%H:%M:%S")

                    result = {
                        "time": ts,
                        "ip": src_ip,
                        "status": status,
                        "fails": ip_fail_counts.get(src_ip, 0),
                        "level": level,
                        "event_type": event_type
                    }
                    save_log(result)
                    return result

                except json.JSONDecodeError:
                    continue

    except Exception as e:
        pass
    return None



def generate_log():
    suricata_event = read_suricata()
    if suricata_event:
        return suricata_event

    # Если Suricata ничего не поймала — возвращаем пустой ответ
    return {
        "time": datetime.datetime.now().strftime("%H:%M:%S"),
        "ip": "waiting...",
        "status": "OK",
        "fails": 0,
        "level": "OK",
        "event_type": "idle"
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/log")
def api_log():
    return jsonify(generate_log())

@app.route("/api/stats")
def api_stats():
    total_fails = sum(ip_fail_counts.values())
    high = sum(1 for f in ip_fail_counts.values() if f >= 12)
    medium = sum(1 for f in ip_fail_counts.values() if 7 <= f < 12)
    return jsonify({
        "high": high,
        "medium": medium,
        "total_logs": total_fails,
        "ips_tracked": len(ip_fail_counts),
        "top_attackers": sorted(ip_fail_counts.items(), key=lambda x: -x[1])[:5]
    })

@app.route("/api/analyze")
def api_analyze():
    ip = request.args.get("ip")
    fails = request.args.get("fails", 0)
    level = request.args.get("level", "LOW")
    try:
        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=150,
            system="You are a cybersecurity analyst. Be brief — 2-3 lines max. Give verdict and one action.",
            messages=[{"role": "user", "content": f"IP {ip} made {fails} suspicious network events detected by Suricata IDS. Threat level: {level}. Analyze."}]
        )
        return jsonify({"verdict": response.content[0].text})
    except Exception as e:
        return jsonify({"verdict": f"AI error: {e}"})

if __name__ == "__main__":
    app.run(debug=True)
