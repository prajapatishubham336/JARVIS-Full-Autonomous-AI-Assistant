from .base import BaseAgent

class VerificationAgent(BaseAgent):
    name = "Verification Agent"
    description = "Checks that research output contains traceable sources."

    def run(self, task, context=None):
        results = (context or {}).get("results", [])
        return {"source_count": len(results),
                "urls_present": sum(bool(x.get("url")) for x in results),
                "note": "Search snippets are leads, not proof. Open primary sources to verify claims."}
