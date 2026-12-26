from .base import BaseAgent

class EmailAgent(BaseAgent):
    name = "Email Agent"
    description = "Prepares email drafts; sending is approval-gated."

    def run(self, task, context=None):
        return {"status": "draft_only",
                "note": "Use the email draft endpoint. Sending requires an approved action."}
