# BURMALDA ANALYZER v1.0
### AI-Powered Cybersecurity Dashboard
Real-time network threat monitoring with Claude AI analysis

---

## What it does

BURMALDA ANALYZER monitors your network traffic in real time using **Suricata IDS**, 
detects suspicious activity, and uses **Claude AI** to analyze threats automatically.

When a suspicious IP is detected, you can click "Ask AI" and get an instant 
verdict from Claude — right in the browser.

---

## Architecture

[Network Traffic] → [Suricata IDS] → [Flask Backend] → [Dashboard]
↓
[Claude AI]
↓
[AI Verdict + Action]

## Features

| Feature | Description |
|--------|-------------|
| 🔴 Live monitoring | Real-time network events from Suricata |
| 🤖 Claude AI analysis | Click "Ask AI" for instant threat verdict |
| 📊 Top Attackers chart | Visual bar chart of suspicious IPs |
| ⏸ Pause / Resume | Control monitoring on demand |
| 📂 Import log file | Analyze any .log file |
| ⬇ Download logs | Export session logs |
| 💾 Auto log saving | Every event saved to logs/burmalda.log |

---

## Quick Start

### Requirements
```bash
sudo apt install suricata -y
pip3 install flask anthropic --break-system-packages
```

### Setup
```bash
git clone https://github.com/YOUR_USERNAME/burmalda-analyzer
cd burmalda-analyzer
```

Edit `app.py` and add your API key:
```python
ANTHROPIC_API_KEY = "sk-ant-..."
```

Configure Suricata interface:
```bash
sudo nano /etc/suricata/suricata.yaml
# Change: - interface: eth0
# To:     - interface: wlan0  (or your interface)
```

### Run
```bash
# Terminal 1 — start Suricata
sudo systemctl start suricata

# Terminal 2 — start dashboard
python3 app.py
```

Open browser: `http://127.0.0.1:5000`

---

## Tech Stack

- **Python 3** + **Flask** — backend
- **Suricata 8.0** — network IDS
- **Claude AI** (Anthropic) — threat analysis
- **HTML / CSS / JavaScript** — frontend

---

## Project Series

This project is documented on YouTube as a dev series:

- EP01 — Building the dashboard from scratch
- EP02 — Connecting Claude AI
- EP03 — Suricata integration (real network logs)

📺 YouTube: https://www.youtube.com/@DigitalPaul-u1z

---

## Built by

Pavel | Cybersecurity Student | Digital College Almaty, Kazakhstan

# burmalda-web
# burmalda-web
# burmalda-web
# burmalda-web
# burmalda-web
