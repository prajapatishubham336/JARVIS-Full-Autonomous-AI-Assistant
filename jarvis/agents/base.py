class BaseAgent:
    name = "Base Agent"
    description = "Base agent"

    def run(self, task: str, context: dict | None = None):
        raise NotImplementedError
