# JARVIS — Full Autonomous Multi-Agent Assistant

A locally hosted, voice-first AI command center built with FastAPI, Groq, browser speech APIs, web research, modular agents, SSE streaming, and approval-gated actions.

## Features
- Dark responsive dashboard with fixed sidebar and live activity feed.
- Groq-powered chat with incremental token streaming.
- Manager/orchestrator, research, verification, writing, file, browser, email and coding agent modules.
- Web search with provider fallback through DDGS.
- Browser automation through Playwright (explicit user request only).
- File upload/list/download.
- Persistent SQLite conversation/task/event memory.
- Voice input and speech output using browser Web Speech APIs.
- Email draft workflow; Gmail sending requires OAuth setup and explicit approval.
- Human approval endpoint for sensitive actions.

## Windows setup (PowerShell)
1. Install Python 3.11 or newer.
2. Extract this ZIP.
3. Open PowerShell in the extracted `JARVIS_Full_Autonomous` folder.
4. Create environment:
   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
5. Create `.env`:
   ```powershell
   Copy-Item .env.example .env
   notepad .env
   ```
6. Add your Groq API key to `.env`.
7. Start:
   ```powershell
   python run.py
   ```
8. Open http://127.0.0.1:8010

Optional browser automation:
```powershell
playwright install chromium
```

## Gmail setup
1. Create a Google Cloud project and enable Gmail API.
2. Configure OAuth consent screen and create an OAuth Desktop application.
3. Download the OAuth JSON and save it as `credentials.json` in the project root.
4. Set `GMAIL_CREDENTIALS_FILE=credentials.json` in `.env`.
5. Restart JARVIS. The first Gmail operation opens Google's local OAuth consent flow.
6. JARVIS creates drafts by default. Sending requires explicit approval from the UI/API.

Never upload `.env`, `credentials.json`, or `data/gmail_token.json`.

## Safety model
- Email sending is approval-gated.
- File operations are limited to the project's `data/uploads` directory.
- Browser automation is initiated only for an explicit user task.
- The assistant cannot guarantee arbitrary website actions; websites may block automation or require user interaction.
- Review actions before approval. Do not use this system for unauthorized access.

## API overview
- `GET /api/health`
- `GET /api/agents`
- `GET /api/tasks`
- `GET /api/events`
- `POST /api/chat` (SSE stream)
- `POST /api/tasks/{task_id}/approve`
- `POST /api/upload`
- `GET /api/files`
- `GET /api/download/{filename}`
- `POST /api/email/draft`
- `POST /api/email/send` (approval required)

## Tests
```powershell
python -m compileall -q jarvis run.py
python -m unittest discover -s tests -v
```
