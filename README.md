# # BURMALDA ANALYZER v1.5
### AI-Powered Cybersecurity Dashboard & Log Analyzer
Real-time network threat monitoring with Cyber-Glass UI & Anthropic Claude AI integration.

---

## 🚀 What it does

BURMALDA ANALYZER monitors your network traffic or server logs in real time using **Suricata IDS**, detects suspicious activity, and uses **Claude AI** to automatically analyze threats and provide mitigation strategies.

The new **v1.5 Update** introduces a futuristic **Gemini-inspired Liquid Glass UI** with advanced log filtering, real-time charts, and full client-side API key management.

---

## 📐 Architecture

[Network Traffic] → [Suricata IDS (eve.json)] ──┐
                                               ├──> [Flask Backend (app.py)] ──> [Glass UI Dashboard]
[Custom Log Files (.log)] ─────────────────────┘                                      │
                                                                                      ▼
                                             [Claude AI API] <── [Secure Client-Side API Key]

---

## ✨ Features & What's New

| Feature | Description | Status |
|--------|-------------|--------|
| 🔮 **Liquid Glass UI** | Futuristic dark/light theme with CSS backdrop-blur and smooth transitions. | **New v1.5** |
| 🔑 **Client-Side API Keys** | No more hardcoding! Enter your Anthropic API key directly via the secure Settings UI. | **New v1.5** |
| 📊 **Advanced Analytics** | Dynamic GeoIP mock-ups, Attack Vector distributions, and Live Incident counters. | **New v1.5** |
| 🔴 **Live Monitoring** | Real-time packet parsing from Suricata IDS (`eve.json`). | Enhanced |
| 🤖 **Claude AI Diagnostics** | One-click "Ask AI" button for instant threat verdicts and iptables/ufw rule generation. | Enhanced |
| 📂 **Log Importer & Export** | Drag-and-drop custom `.log` files or download session history in one click. | Stable |

---

## 🛠 Quick Start

### 1. Requirements & Dependencies
```bash
# Install Suricata IDS
sudo apt update && sudo apt install suricata -y

# Install Python packages
pip3 install flask anthropic --break-system-packages

2. Setup & Installation
Bash

git clone [https://github.com/YOUR_USERNAME/burmalda-analyzer](https://github.com/YOUR_USERNAME/burmalda-analyzer)
cd burmalda-analyzer

3. Configure Suricata (Optional for live network)

Ensure Suricata outputs to EVE JSON format and uses your active network interface:
Bash

sudo nano /etc/suricata/suricata.yaml
# Verify or change: - interface: eth0 (or wlan0)

4. Run the Application
Bash

# Terminal 1: Start Suricata IDS
sudo systemctl start suricata

# Terminal 2: Run Flask Server
python3 app.py

Open your browser and navigate to: http://127.0.0.1:5000

💡 Important: Go to the Settings gear icon in the dashboard, select Anthropic Claude, paste your API key, and save!
🧰 Tech Stack

    Backend: Python 3 + Flask (REST API, log tailing)

    IDS Engine: Suricata 8.0 (EVE JSON event tracking)

    AI Engine: Anthropic Claude API (Threat assessment & mitigation)

    Frontend: HTML5, Tailwind CSS (Glassmorphism), Vanilla JavaScript, Chart.js

📺 Project Vlog Series

Follow the development journey step-by-step on YouTube:

    EP01 — Building the dashboard from scratch

    EP02 — Connecting Claude AI & dynamic prompting

    EP03 — Suricata integration (real network logs parsing)

📺 YouTube Channel: DigitalPaul
👤 Built by

Pavel | Cybersecurity Student

Digital College Almaty, Kazakhstan
