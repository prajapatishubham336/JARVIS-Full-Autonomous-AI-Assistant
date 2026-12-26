from ddgs import DDGS
from ..config import SEARCH_MAX_RESULTS
from .base import BaseAgent

class ResearchAgent(BaseAgent):
    name = "Research Agent"
    description = "Searches the public web and returns source-backed results."

    def run(self, task: str, context=None):
        errors = []
        for backend in ("bing", "auto", "brave", "duckduckgo"):
            try:
                with DDGS() as ddgs:
                    results = ddgs.text(task, max_results=SEARCH_MAX_RESULTS, backend=backend)
                rows = [{"title": x.get("title",""), "url": x.get("href",""),
                         "snippet": x.get("body","")} for x in results]
                if rows:
                    return rows
            except Exception as exc:
                errors.append(f"{backend}: {str(exc)[:120]}")
        raise RuntimeError("Web search failed. " + " | ".join(errors))

