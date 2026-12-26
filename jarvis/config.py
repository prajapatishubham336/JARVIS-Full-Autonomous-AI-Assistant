import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b").strip()
SEARCH_MAX_RESULTS = int(os.getenv("SEARCH_MAX_RESULTS", "6"))
MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "20"))
UPLOAD_DIR = ROOT / "data" / "uploads"
LOG_DIR = ROOT / "data" / "logs"
DB_PATH = ROOT / "data" / "jarvis.db"
GMAIL_CREDENTIALS_FILE = ROOT / os.getenv("GMAIL_CREDENTIALS_FILE", "credentials.json")
GMAIL_TOKEN_FILE = ROOT / os.getenv("GMAIL_TOKEN_FILE", "data/gmail_token.json")
for directory in (UPLOAD_DIR, LOG_DIR, DB_PATH.parent):
    directory.mkdir(parents=True, exist_ok=True)
