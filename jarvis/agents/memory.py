from .base import BaseAgent
from ..services.database import get_history

class MemoryAgent(BaseAgent):
    name = "Memory Agent"
    description = "Retrieves recent conversation context."

    def run(self, task, context=None):
        return get_history(12)
