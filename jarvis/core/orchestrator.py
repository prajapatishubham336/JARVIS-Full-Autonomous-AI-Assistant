import json
from ..agents.research import ResearchAgent
from ..agents.verification import VerificationAgent
from ..agents.writing import WritingAgent
from ..agents.file_agent import FileAgent
from ..agents.browser import BrowserAgent
from ..agents.coding import CodingAgent
from ..agents.email import EmailAgent
from ..agents.memory import MemoryAgent
from ..agents.personal import PersonalAssistantAgent
from ..agents.data_analysis import DataAnalysisAgent
from ..services import database

AGENTS = [
    ResearchAgent(), VerificationAgent(), WritingAgent(), FileAgent(),
    BrowserAgent(), CodingAgent(), EmailAgent(), MemoryAgent(),
    PersonalAssistantAgent(), DataAnalysisAgent()
]

def public_agents():
    return [{"name": a.name, "description": a.description, "status": "ready"} for a in AGENTS]

def choose_route(message: str) -> str:
    text = message.lower()
    if any(k in text for k in ("search", "latest news", "research", "find online", "internet", "web")):
        return "research"
    if any(k in text for k in ("email", "gmail", "send mail", "draft mail")):
        return "email"
    if any(k in text for k in ("file", "upload", "folder", "document")):
        return "files"
    if any(k in text for k in ("website", "open url", "browse", "browser")):
        return "browser"
    if any(k in text for k in ("code", "python", "debug", "program")):
        return "coding"
    if any(k in text for k in ("excel", "csv", "analyze data", "spreadsheet")):
        return "data"
    return "general"

def run_research(message: str):
    research = ResearchAgent()
    results = research.run(message)
    verification = VerificationAgent().run(message, {"results": results})
    return results, verification

def agent_for(route):
    return {
        "research": "Research Agent",
        "email": "Email Agent",
        "files": "File Agent",
        "browser": "Browser Agent",
        "coding": "Coding Agent",
        "data": "Data Analysis Agent",
        "general": "Manager Agent",
    }[route]
