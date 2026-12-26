import json, sqlite3, uuid
from datetime import datetime, timezone
from ..config import DB_PATH

def connect():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS tasks (
          id TEXT PRIMARY KEY, request TEXT NOT NULL, status TEXT NOT NULL,
          created_at TEXT NOT NULL, result TEXT DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS events (
          id INTEGER PRIMARY KEY AUTOINCREMENT, task_id TEXT, agent TEXT,
          message TEXT, status TEXT, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS conversations (
          id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT NOT NULL,
          content TEXT NOT NULL, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS approvals (
          token TEXT PRIMARY KEY, action TEXT NOT NULL, payload TEXT NOT NULL,
          status TEXT NOT NULL, created_at TEXT NOT NULL
        );
        """)

def now():
    return datetime.now(timezone.utc).isoformat()

def create_task(request):
    task_id = str(uuid.uuid4())
    with connect() as db:
        db.execute("INSERT INTO tasks(id,request,status,created_at) VALUES(?,?,?,?)",
                   (task_id, request, "running", now()))
    return task_id

def update_task(task_id, status, result=""):
    with connect() as db:
        db.execute("UPDATE tasks SET status=?, result=? WHERE id=?", (status, result, task_id))

def add_event(task_id, agent, message, status="info"):
    with connect() as db:
        db.execute("INSERT INTO events(task_id,agent,message,status,created_at) VALUES(?,?,?,?,?)",
                   (task_id, agent, message, status, now()))

def list_tasks(limit=30):
    with connect() as db:
        return [dict(r) for r in db.execute("SELECT * FROM tasks ORDER BY created_at DESC LIMIT ?", (limit,))]

def list_events(limit=80):
    with connect() as db:
        return [dict(r) for r in db.execute("SELECT * FROM events ORDER BY id DESC LIMIT ?", (limit,))]

def save_message(role, content):
    with connect() as db:
        db.execute("INSERT INTO conversations(role,content,created_at) VALUES(?,?,?)",
                   (role, content, now()))

def get_history(limit=12):
    with connect() as db:
        rows = db.execute("SELECT role,content FROM conversations ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    return [{"role": r["role"], "content": r["content"]} for r in reversed(rows)]

def create_approval(action, payload):
    token = str(uuid.uuid4())
    with connect() as db:
        db.execute("INSERT INTO approvals(token,action,payload,status,created_at) VALUES(?,?,?,?,?)",
                   (token, action, json.dumps(payload), "pending", now()))
    return token

def consume_approval(token, action):
    with connect() as db:
        row = db.execute("SELECT * FROM approvals WHERE token=? AND action=?", (token, action)).fetchone()
        if not row or row["status"] != "approved":
            return None
        db.execute("UPDATE approvals SET status='used' WHERE token=?", (token,))
        return json.loads(row["payload"])

def set_approval(token, approved):
    with connect() as db:
        cur = db.execute("UPDATE approvals SET status=? WHERE token=? AND status='pending'",
                         ("approved" if approved else "rejected", token))
        return cur.rowcount == 1
