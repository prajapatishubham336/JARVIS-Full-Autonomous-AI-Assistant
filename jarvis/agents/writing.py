from .base import BaseAgent

class WritingAgent(BaseAgent):
    name = "Writing Agent"
    description = "Turns verified research into a readable summary."

    def run(self, task, context=None):
        return {"instruction": "Summarize the supplied source results. Cite URLs. Clearly label uncertainty.",
                "results": (context or {}).get("results", [])}
