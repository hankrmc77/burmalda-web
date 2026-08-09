# 🛡️ BURMALDA ANALYZER v1.5.1
### AI-Powered Cybersecurity Dashboard & Real-Time Log Analyzer

Real-time network threat monitoring powered by **Suricata IDS** with a futuristic **Cyber-Glass UI** and **Multi-AI Intelligence**.

---

## 📸 Screenshots

| Light Theme (Liquid Glass) | Dark Cyber Theme |
| :---: | :---: |
| ![Light UI](screenshots/light.png) | ![Dark UI](screenshots/dark.png) |


---

## 🚀 What it does

**BURMALDA ANALYZER** — это веб-интерфейс центров мониторинга (SOC) нового поколения. Он перехватывает сетевой трафик и алерты от **Suricata IDS** в реальном времени, подсчитывает уровни угроз и использует нейросети для моментальной выдачи вердикта и рекомендаций по блокировке опасных IP.

Обновление **v1.5** приносит полностью переработанный **Liquid Glass UI**, динамический интерактивный фон, поддержку нескольких ИИ-провайдеров и гибкое управление настройками на стороне клиента.

---

## 📐 Architecture

```text
[ Network Traffic ] ➔ [ Suricata IDS (eve.json) ] ──┐
                                                    ├──> [ Flask Backend (app.py) ] ──> [ Glass UI Dashboard ]
[ Custom Log Files (.log) ] ────────────────────────┘                                          │
                                                                                               ▼
                                                       [ Gemini / Claude / OpenAI / DeepSeek ] <── [ Multi-AI API Key ]
✨ Features & What's NewFeatureDescriptionStatus🔮 Liquid Glass UIФутуристичный дизайн с backdrop-blur, анимированной сеткой частиц и переключением Светлой / Тёмной темы.New v1.5🤖 Multi-AI IntelligenceПоддержка Gemini 2.5 Flash, Claude 3.5, GPT-4o-mini и DeepSeek для анализа атак.New v1.5🔑 Client-Side API KeysВвод API-ключей напрямую через интерфейс настроек без хардкода в бэкенде + Demo Mode.New v1.5🔴 Live Stream MonitoringПрямое чтение и парсинг алертов Suricata (eve.json) без потери производительности.Enhanced📊 Threat Level ScoringАвтоматический рассчёт риска (OK / LOW / MEDIUM / HIGH) по активности скомпрометированных IP.Enhanced📂 Log Importer & ExportИмпорт кастомных файлов логов и экспорт отчётов сессии в один клик.Stable

🛠 Quick Start
1. Requirements & Dependencies
Bash

# Установка Suricata IDS (Linux / Kali Linux)
sudo apt update && sudo apt install suricata -y

# Установка зависимостей Python
pip3 install flask google-genai anthropic openai

2. Setup & Installation
Bash

git clone [https://github.com/YOUR_USERNAME/burmalda-analyzer.git](https://github.com/YOUR_USERNAME/burmalda-analyzer.git)
cd burmalda-analyzer

3. Run the Application
Bash

# Терминал 1: Убедись, что Suricata запущена
sudo systemctl start suricata

# Терминал 2: Запусти Flask сервер (с правами root для чтения /var/log/suricata/eve.json)
sudo python3 app.py

Открой браузер и перейди по адресу: http://127.0.0.1:5000

    💡 Совет: Открой иконку настроек (⚙️ Settings) на дашборде, выбери нужного ИИ-провайдера и вставь свой API-ключ!

🧰 Tech Stack

    Backend: Python 3, Flask (REST API, real-time log parsing)

    IDS Engine: Suricata IDS (EVE JSON event tracking)

    AI Engine: Google Gemini, Anthropic Claude, OpenAI, DeepSeek

    Frontend: HTML5, Tailwind CSS (Glassmorphism), Vanilla JavaScript, Canvas API

👤 Author

Pavel Gnezdilov | Cybersecurity Student

Digital College — Almaty, Kazakhstan
