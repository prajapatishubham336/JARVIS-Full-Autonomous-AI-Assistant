from .base import BaseAgent

class DataAnalysisAgent(BaseAgent):
    name = "Data Analysis Agent"
    description = "Plans analysis of uploaded CSV and spreadsheet files."

    def run(self, task, context=None):
        return {"task": task, "note": "Select an uploaded data file before analysis."}
