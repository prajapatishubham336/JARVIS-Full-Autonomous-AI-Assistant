from .base import BaseAgent

class CodingAgent(BaseAgent):
    name = "Coding Agent"
    description = "Helps plan, explain, generate and debug code through the LLM."

    def run(self, task, context=None):
        return {"task": task, "mode": "code_assistance",
                "note": "Code changes are proposed for review; no files are overwritten automatically."}
