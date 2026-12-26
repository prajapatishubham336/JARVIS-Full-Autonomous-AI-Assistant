import unittest
from jarvis.core.orchestrator import choose_route, public_agents

class RoutingTests(unittest.TestCase):
    def test_research_route(self):
        self.assertEqual(choose_route("search latest AI news"), "research")
    def test_email_route(self):
        self.assertEqual(choose_route("draft an email"), "email")
    def test_agent_registry(self):
        self.assertGreaterEqual(len(public_agents()), 8)

if __name__ == "__main__":
    unittest.main()
