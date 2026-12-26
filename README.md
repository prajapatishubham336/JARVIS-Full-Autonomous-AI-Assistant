# 🤖 JARVIS – Full Autonomous AI Assistant

<p align="center">
  <strong>An Advanced AI Assistant with Multi-Agent Architecture, LLM Integration, Memory, Research, Browser Automation and Web Interface.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python" />
  <img src="https://img.shields.io/badge/AI-Multi--Agent-purple" />
  <img src="https://img.shields.io/badge/LLM-Integrated-green" />
  <img src="https://img.shields.io/badge/Interface-Web-orange" />
  <img src="https://img.shields.io/badge/Status-Development-yellow" />
</p>

---
<img width="1349" height="639" alt="image" src="https://github.com/user-attachments/assets/6eda1cd8-a70c-4611-a246-d1e4125350ee" />
---

## 📌 About The Project

**JARVIS – Full Autonomous AI Assistant** is an AI assistant project designed around a modular multi-agent architecture.

The project contains dedicated agents for browser operations, coding, data analysis, email, file management, memory, personal assistance, research, verification and writing.

It also includes an orchestration layer, LLM and database services, a web application and a dedicated frontend.

The goal is to build an intelligent AI assistant capable of handling different types of tasks through specialized agents and a centralized orchestration system.

## ✨ Project Modules

### 🧠 Multi-Agent System

The project includes the following specialized agent modules:

- **Base Agent** – Common agent foundation.
- **Browser Agent** – Browser-related operations.
- **Coding Agent** – Coding-related tasks.
- **Data Analysis Agent** – Data analysis tasks.
- **Email Agent** – Email-related operations.
- **File Agent** – File management tasks.
- **Memory Agent** – Memory-related functionality.
- **Personal Agent** – Personal assistance.
- **Research Agent** – Research-related tasks.
- **Verification Agent** – Verification tasks.
- **Writing Agent** – Writing and content generation.

### ⚙️ Core Architecture

- Centralized agent orchestration.
- Modular application configuration.
- Shared application models.
- Separate service layer.

### 🔌 Services

- LLM service.
- Database service.
- Gmail service.

### 🌐 Web Interface

The project includes a separate web interface built with:

- HTML
- CSS
- JavaScript

### 💾 Data Management

- SQLite database.
- Logs directory.
- Memory directory.
- Uploads directory.

---

## 📁 Project Structure

The following structure is based on the actual project directory.

```text
JARVIS_Full_Autonomous/
│
├── .env
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── run.py
│
├── data/
│   ├── jarvis.db
│   ├── logs/
│   │   └── .gitkeep
│   │
│   ├── memory/
│   │   └── .gitkeep
│   │
│   └── uploads/
│       └── .gitkeep
│
├── jarvis/
│   ├── config.py
│   ├── models.py
│   ├── webapp.py
│   ├── __init__.py
│   │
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
│   │   ├── writing.py
│   │   └── __init__.py
│   │
│   ├── core/
│   │   ├── orchestrator.py
│   │   └── __init__.py
│   │
│   └── services/
│       ├── database.py
│       ├── gmail.py
│       ├── llm.py
│       └── __init__.py
│
├── tests/
│   └── test_core.py
│
└── web/
    ├── app.js
    ├── index.html
    └── styles.css
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| LLM Integration | AI-powered responses |
| SQLite | Database |
| HTML | Web structure |
| CSS | Web styling |
| JavaScript | Frontend interactions |
| Gmail Service | Email integration |
| Pytest / Tests | Application testing |

---

## 🚀 Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/prajapatishubham336/JARVIS-Full-Autonomous-AI-Assistant.git
```

### 2. Open Project Directory

```bash
cd JARVIS-Full-Autonomous
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create your `.env` file using the example:

```powershell
Copy-Item .env.example .env
```

Add the required API keys and configuration values according to `.env.example`.

**Important:** Never upload your actual `.env` file or API credentials to GitHub.

### 6. Run JARVIS

```bash
python run.py
```

---

## 🧪 Testing

Run the project tests using:

```bash
pytest tests/
```

---

## 📂 Important Files

| File | Description |
|---|---|
| `run.py` | Main application launcher |
| `jarvis/config.py` | Application configuration |
| `jarvis/models.py` | Application data models |
| `jarvis/webapp.py` | Web application module |
| `jarvis/core/orchestrator.py` | Agent orchestration |
| `jarvis/services/llm.py` | LLM service |
| `jarvis/services/database.py` | Database service |
| `jarvis/services/gmail.py` | Gmail service |
| `web/index.html` | Web interface |
| `web/styles.css` | Interface styling |
| `web/app.js` | Frontend JavaScript |
| `requirements.txt` | Python dependencies |

---

## 🔐 Security

- Keep API keys and credentials inside `.env`.
- Never commit private credentials.
- Protect database and user information.
- Use `.gitignore` to exclude local and generated files.

---

## 🔮 Future Development

Potential areas for further development:

- Advanced voice interaction.
- Improved long-term memory.
- More autonomous multi-agent workflows.
- Advanced browser and computer automation.
- Expanded research capabilities.
- Better task planning and verification.
- Improved web dashboard.

---

## 👨‍💻 Author

**Shubham Prajapati**

AI / ML & Python Developer

GitHub: [@prajapatishubham336](https://github.com/prajapatishubham336)

Project Repository: [JARVIS – Full Autonomous AI Assistant](https://github.com/prajapatishubham336/JARVIS-Full-Autonomous-AI-Assistant)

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
