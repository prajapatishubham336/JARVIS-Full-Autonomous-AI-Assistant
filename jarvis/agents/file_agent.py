from pathlib import Path
from ..config import UPLOAD_DIR
from .base import BaseAgent

class FileAgent(BaseAgent):
    name = "File Agent"
    description = "Lists and inspects files uploaded to the JARVIS workspace."

    def run(self, task, context=None):
        files = [{"name": p.name, "bytes": p.stat().st_size}
                 for p in UPLOAD_DIR.iterdir() if p.is_file()]
        return files
