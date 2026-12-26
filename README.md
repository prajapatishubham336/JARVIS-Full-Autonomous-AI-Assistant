# 🤖 JARVIS – Full Autonomous AI Assistant

An advanced Python-based AI Assistant built with a modular multi-agent architecture, LLM integration, memory management, research, browser automation, coding assistance, email integration, data analysis, and a modern web interface.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python" />
  <img src="https://img.shields.io/badge/AI-Multi--Agent-purple" />
  <img src="https://img.shields.io/badge/LLM-Integrated-green" />
  <img src="https://img.shields.io/badge/Interface-Web-orange" />
  <img src="https://img.shields.io/badge/Status-Development-yellow" />
</p>

---
## 🌐 Live Demo

**Live Website:** (https://jarvis-full-autonomous-ai-assistant.onrender.com/)

**GitHub Repository:** [JARVIS – Full Autonomous AI Assistant](https://github.com/prajapatishubham336/JARVIS-Full-Autonomous-AI-Assistant)

---

<img width="1349" height="639" alt="image" src="https://github.com/user-attachments/assets/6eda1cd8-a70c-4611-a246-d1e4125350ee" />

---

## 🚀 Project Overview

JARVIS is a Python-based AI assistant designed around specialized agent modules and a central orchestrator.

The project includes a web interface, AI service integrations, database management, and separate modules for different assistant tasks.

---

## ✨ Project Modules

- **Multi-Agent Architecture:** Separate modules for specialized AI tasks.
- **LLM Integration:** Groq API integration.
- **Research Agent:** Research-related task module.
- **Browser Agent:** Browser-related automation module.
- **Coding Agent:** Coding assistance module.
- **Data Analysis Agent:** Data analysis module.
- **Memory Agent:** Memory management module.
- **Email Agent:** Gmail integration module.
- **Writing Agent:** Writing-related task module.
- **Verification Agent:** Output verification module.
- **Web Interface:** Browser-based JARVIS interface.

*Note: The modules listed above describe the project architecture; individual capabilities depend on their implementation and configuration.*

---

## 🛠️ Technology Stack

- Python
- FastAPI / Uvicorn
- Groq API
- SQLite
- HTML
- CSS
- JavaScript
- Docker
- Render Cloud Deployment
- Gmail OAuth Integration (optional)

---

## 📁 Project Structure

```text
JARVIS_Full_Autonomous/
│
├── data/
│   ├── jarvis.db
│   ├── logs/
│   ├── memory/
│   └── uploads/
│
├── jarvis/
│   ├── agents/
│   │   ├── base.py
│   │   ├── browser.py
│   │   ├── coding.py
│   │   ├── data_analysis.py
│   │   ├── email.py
│   │   ├── file_agent.py
│   │   ├── memory.py
│   │   ├── personal.py
│   │   ├── research.py
│   │   ├── verification.py
│   │   └── writing.py
│   │
│   ├── core/
│   │   └── orchestrator.py
│   │
│   ├── services/
│   │   ├── database.py
│   │   ├── gmail.py
│   │   └── llm.py
│   │
│   ├── config.py
│   ├── models.py
│   ├── webapp.py
│   └── __init__.py
│
├── tests/
│   └── test_core.py
│
├── web/
│   ├── app.js
│   ├── index.html
│   └── styles.css
│
├── .env.example
├── .gitignore
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── run.py
├── LICENSE
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/prajapatishubham336/JARVIS-Full-Autonomous-AI-Assistant.git

cd JARVIS-Full-Autonomous-AI-Assistant
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create your `.env` file:

```powershell
Copy-Item .env.example .env
```

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b

GMAIL_CREDENTIALS_FILE=credentials.json
GMAIL_TOKEN_FILE=data/gmail_token.json

HOST=127.0.0.1
PORT=8010

SEARCH_MAX_RESULTS=6
MAX_UPLOAD_MB=20
```

Get your API key from:

https://console.groq.com/keys

Gmail OAuth configuration is optional.

---

### 5. Run JARVIS Locally

```bash
python run.py
```

Open the application in your browser using the local server address and port shown in the terminal.

## 🐳 Docker Deployment

Build the Docker image:

```bash
docker build -t jarvis-ai .
```

Run the container:

```bash
docker run --name jarvis-container -p 10000:10000 -e PORT=10000 --env-file .env jarvis-ai
```

Open:

http://localhost:10000

---

## ☁️ Render Cloud Deployment

JARVIS is deployed using Docker on Render.

**Live Application:**

https://jarvis-full-autonomous-ai-assistant.onrender.com/

Deployment configuration:

- Platform: Render
- Runtime: Docker
- Repository: GitHub
- Branch: main
- Dockerfile: `./Dockerfile`
- Server: Uvicorn
- Host: `0.0.0.0`
- Port: Render-provided `PORT` environment variable

Required environment variable:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Configure optional Gmail credentials separately through secure deployment configuration.

## 🔐 Security Notes

- Never upload `.env` files or API keys to GitHub.
- Keep Gmail OAuth credentials private.
- Use secure environment variables for production secrets.
- Configure persistent storage for SQLite database and uploaded files before relying on production data.

## 🧪 Testing

Run the project's tests using:

```bash
pytest tests/
```

## 📌 Future Improvements

- Production-grade persistent database.
- Improved authentication and user management.
- More specialized AI agents.
- Reliable background task execution.
- Enhanced voice interaction.
- Monitoring and logging.
- Production security and scalability.

## 👨‍💻 Author

**Shubham Prajapati**

AI & ML Engineer

GitHub: https://github.com/prajapatishubham336

---

⭐ If you find this project interesting, consider giving it a star on GitHub!

**JARVIS – Building the Future of Autonomous AI Assistants.** 🤖

---

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>Built with ❤️ by Shubham Prajapati</strong>
</p>

<p align="center">
  🤖 JARVIS – Building an Intelligent AI Assistant
</p>
