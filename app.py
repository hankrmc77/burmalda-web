import datetime
import json
import os
from flask import Flask, jsonify, render_template, request

# Создаём папку для логов, если её нет
os.makedirs("logs", exist_ok=True)
LOG_FILE = "logs/burmalda.log"
SURICATA_LOG = "/var/log/suricata/eve.json"

app = Flask(__name__)

# Глобальное хранилище данных
ip_fail_counts = {}
suricata_position = 0


def get_threat_level(fails):
    """Определение уровня угрозы по количеству инцидентов"""
    if fails >= 12:
        return "HIGH"
    elif fails >= 7:
        return "MEDIUM"
    elif fails >= 3:
        return "LOW"
    return "OK"


def save_log(entry):
    """Сохранение лога в локальный файл burmalda.log"""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(
            f"{entry['time']} | {entry['ip']} | {entry['status']} | {entry['level']} | fails:{entry['fails']}\n"
        )


def read_suricata():
    global suricata_position

    if not os.path.exists(SURICATA_LOG):
        return None

    try:
        with open(SURICATA_LOG, "r", encoding="utf-8") as f:
            f.seek(0, 2)
            file_size = f.tell()

            # При первом запуске отступаем на 15 КБ назад, чтобы подтянуть последние события
            if suricata_position == 0:
                suricata_position = max(0, file_size - 15000)

            f.seek(suricata_position)

            # Читаем строго построчно, чтобы не терять события
            while True:
                line = f.readline()
                if not line:
                    break # Дошли до конца файла, ждем новых записей

                # Фиксируем позицию строго ПОСЛЕ прочитанной строки
                suricata_position = f.tell()

                try:
                    event = json.loads(line.strip())
                    event_type = event.get("event_type", "")
                    src_ip = event.get("src_ip", "")

                    # Игнорируем только пустые записи и чистый 127.0.0.1
                    if not src_ip or src_ip == "127.0.0.1":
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
        print(f"[!] Ошибка чтения Suricata: {e}")

    return None

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/log")
def api_log():
    event = read_suricata()
    return jsonify(event if event else {})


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
        "top_attackers": sorted(ip_fail_counts.items(), key=lambda x: -x[1])[
            :5
        ],
    })


@app.route("/api/clear", methods=["POST"])
def api_clear():
    global ip_fail_counts
    ip_fail_counts.clear()
    return jsonify({"status": "cleared"})


@app.route("/api/analyze")
def api_analyze():
    ip = request.args.get("ip", "unknown")
    fails = request.args.get("fails", 0)
    level = request.args.get("level", "LOW")
    provider = request.args.get("provider", "gemini").lower()
    user_key = request.args.get("api_key", "").strip()

    system_prompt = (
        "You are a cybersecurity analyst. Be brief — 2 lines max. Give verdict"
        " and one action."
    )
    user_prompt = (
        f"IP {ip} made {fails} suspicious network events. Threat level:"
        f" {level}. Analyze."
    )

    # Демо-режим, если ключ не передан
    if not user_key or "твой" in user_key or "your_" in user_key:
        return jsonify({
            "verdict": (
                f"[Demo Mode] {provider.upper()} считает IP {ip} опасным."
                " Рекомендация: Заблокировать."
            )
        })

    try:
        if provider == "claude":
            import anthropic

            client = anthropic.Anthropic(api_key=user_key)
            response = client.messages.create(
                model="claude-3-5-haiku-latest",
                max_tokens=150,
                system=system_prompt,
                messages=[{"role": "user", "content": user_prompt}],
            )
            return jsonify({"verdict": response.content[0].text})

        elif provider == "openai":
            import openai

            client = openai.OpenAI(api_key=user_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                max_tokens=150,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )
            return jsonify({"verdict": response.choices[0].message.content})

        elif provider == "gemini":
            from google import genai

            client = genai.Client(api_key=user_key)
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"{system_prompt}\n\n{user_prompt}",
            )
            return jsonify({"verdict": response.text})

        elif provider == "deepseek":
            import openai

            client = openai.OpenAI(
                api_key=user_key, base_url="https://api.deepseek.com/v1"
            )
            response = client.chat.completions.create(
                model="deepseek-chat",
                max_tokens=150,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )
            return jsonify({"verdict": response.choices[0].message.content})

    except Exception as e:
        return jsonify({"verdict": f"Ошибка {provider.upper()}: {str(e)}"})


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
