from .base import BaseAgent

class PersonalAssistantAgent(BaseAgent):
    name = "Personal Assistant Agent"
    description = "Handles general planning, reminders and assistant workflows."

    def run(self, task, context=None):
        return {"task": task, "status": "plan_required"}
