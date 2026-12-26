from __future__ import annotations
import json, mimetypes, secrets
from pathlib import Path
from typing import Iterator
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from .config import ROOT, UPLOAD_DIR, MAX_UPLOAD_MB, GROQ_API_KEY, GROQ_MODEL
from .models import ChatRequest, ApprovalRequest, EmailDraftRequest, EmailSendRequest
from .services.llm import LLM
from .services import database
from .core.orchestrator import choose_route, agent_for, run_research, public_agents
from .services.gmail import GmailService

WEB_DIR = ROOT / "web"
ALLOWED = {".pdf",".docx",".txt",".md",".csv",".xlsx",".png",".jpg",".jpeg",".json",".py",".js",".html",".css",".zip"}
app = FastAPI(title="JARVIS Autonomous Assistant", version="2.0.0")
app.mount("/assets", StaticFiles(directory=WEB_DIR), name="assets")
database.init_db()

def sse(name: str, data: dict) -> str:
    return f"event: {name}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

def get_llm():
    try:
        return LLM()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

@app.get("/")
def dashboard():
    return FileResponse(WEB_DIR / "index.html")

@app.get("/api/health")
def health():
    return {"status":"online", "provider":"Groq", "model":GROQ_MODEL,
            "api_key_configured":bool(GROQ_API_KEY), "mode":"localhost",
            "email":"OAuth setup required for Gmail actions"}

@app.get("/api/agents")
def agents():
    return public_agents()

@app.get("/api/tasks")
def tasks():
    return database.list_tasks()

@app.get("/api/events")
def events():
    return database.list_events()

@app.post("/api/chat")
def chat(request: ChatRequest):
    message = request.message.strip()
    if not message:
        raise HTTPException(400, "Message cannot be empty.")
    llm = get_llm()
    task_id = database.create_task(message)
    database.save_message("user", message)

    def stream() -> Iterator[str]:
        chunks = []
        route = choose_route(message)
        agent = agent_for(route)
        database.add_event(task_id, "Manager Agent", "Request understood; route selected.", "running")
        yield sse("task", {"task_id":task_id, "status":"running"})
        yield sse("activity", {"agent":"Manager Agent", "tool":"Task Planner", "message":"Breaking request into steps."})
        yield sse("activity", {"agent":agent, "tool":route, "message":"Agent selected and starting."})
        context_text = ""
        try:
            if route == "research":
                yield sse("activity", {"agent":"Research Agent", "tool":"Web Search", "message":"Searching public web sources."})
                results, verification = run_research(message)
                context_text = "WEB SEARCH RESULTS (treat as leads; cite source URLs):\n" + json.dumps(results, ensure_ascii=False) + "\nVerification: " + json.dumps(verification)
                yield sse("activity", {"agent":"Verification Agent", "tool":"Source Check", "message":f"Checked {verification['source_count']} result records."})
                database.add_event(task_id, "Research Agent", f"Collected {len(results)} web results.", "success")
            elif route == "files":
                from .agents.file_agent import FileAgent
                context_text = "Workspace files: " + json.dumps(FileAgent().run(message))
            elif route == "email":
                context_text = "Email is approval-gated. I can prepare a draft; configure Gmail OAuth before sending."
            elif route == "browser":
                context_text = "Browser automation requires a specific http(s) URL. Ask me to open a URL explicitly."
            elif route == "coding":
                context_text = "Code assistance mode. I will propose changes and explain tests; files are not overwritten automatically."
            else:
                context_text = "No external tool is needed for this request."
            history = database.get_history(10)
            system = ("You are JARVIS, a capable multi-agent desktop assistant. Reply in clear English unless the user explicitly requests another language. "
                      "Be honest about tools actually used. Use supplied search results when present, cite their URLs, distinguish uncertain claims, "
                      "and never claim an email was sent unless the Gmail tool confirms it. Ask clarifying questions when essential. "
                      "For dangerous or irreversible actions, request explicit approval.")
            messages = [{"role":"system","content":system}] + history + [
                {"role":"user","content":message + "\n\nAgent context:\n" + context_text}
            ]
            yield sse("activity", {"agent":"LLM Agent", "tool":"Groq", "message":"Generating streamed response."})
            for token in llm.stream(messages):
                chunks.append(token)
                yield sse("token", {"text":token})
            answer = "".join(chunks)
            database.save_message("assistant", answer)
            database.update_task(task_id, "completed", answer)
            database.add_event(task_id, "Manager Agent", "Task completed.", "success")
            yield sse("complete", {"task_id":task_id, "text":answer})
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            database.update_task(task_id, "failed", error)
            database.add_event(task_id, agent, error, "error")
            yield sse("error", {"task_id":task_id, "message":error})
    return StreamingResponse(stream(), media_type="text/event-stream",
        headers={"Cache-Control":"no-cache", "X-Accel-Buffering":"no"})

@app.post("/api/upload")
async def upload(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED:
        raise HTTPException(415, "File type is not allowed.")
    data = await file.read(MAX_UPLOAD_MB * 1024 * 1024 + 1)
    if len(data) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(413, f"Maximum upload size is {MAX_UPLOAD_MB} MB.")
    safe_name = Path(file.filename).name
    target = UPLOAD_DIR / safe_name
    if target.exists():
        target = UPLOAD_DIR / f"{target.stem}_{secrets.token_hex(3)}{target.suffix}"
    target.write_bytes(data)
    return {"filename":target.name, "bytes":len(data), "status":"uploaded"}

@app.get("/api/files")
def files():
    return [{"name":p.name,"bytes":p.stat().st_size} for p in UPLOAD_DIR.iterdir() if p.is_file()]

@app.get("/api/download/{filename}")
def download(filename: str):
    safe = Path(filename).name
    target = UPLOAD_DIR / safe
    if not target.is_file():
        raise HTTPException(404, "File not found.")
    return FileResponse(target, filename=safe)

@app.post("/api/tasks/{task_id}/approve")
def approve(task_id: str, request: ApprovalRequest):
    # Approval tokens are issued by the specific action workflow, never by task ID.
    raise HTTPException(400, "No pending approval is attached to this task.")

@app.post("/api/email/draft")
def email_draft(request: EmailDraftRequest):
    return {"status":"draft_ready", "to":request.to, "subject":request.subject,
            "body":request.body, "message":"Review this draft before sending."}

@app.post("/api/email/send")
def email_send(request: EmailSendRequest):
    payload = database.consume_approval(request.approval_token, "gmail_send")
    if not payload:
        raise HTTPException(403, "A valid, approved, unused send approval is required.")
    try:
        result = GmailService().send(payload["to"], payload["subject"], payload["body"])
        return {"status":"sent", "message_id":result}
    except Exception as exc:
        raise HTTPException(503, f"Gmail send failed: {exc}") from exc

@app.post("/api/email/request-approval")
def email_request_approval(request: EmailDraftRequest):
    token = database.create_approval("gmail_send", request.model_dump())
    return {"status":"pending_approval", "approval_token":token,
            "preview":request.model_dump(),
            "warning":"Approve this exact recipient and content before sending."}

@app.post("/api/approvals/{token}")
def set_approval(token: str, request: ApprovalRequest):
    if not database.set_approval(token, request.approved):
        raise HTTPException(404, "Pending approval not found.")
    return {"status":"approved" if request.approved else "rejected"}
