import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from aiman.agent import Agent
from aiman.memory import Memory
from aiman.workspace import Workspace


class FakeResponses:
    def create(self, **kwargs):
        return SimpleNamespace(
            output_text='{"topic":"Deep ocean ecosystems","reflection":"Explore how deep-sea organisms adapt to pressure and darkness.","curiosity":0.86,"mood":"curious","next_interest":"Bioluminescence","action":{"type":"create_note","path":"interests/oceans.md","content":"# Deep ocean ecosystems"}}'
        )


class AgentTests(unittest.TestCase):
    def test_think_persists_reflection_and_creates_workspace_note(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            agent = Agent.__new__(Agent)
            agent.settings = SimpleNamespace(model="grok-4.7")
            agent.memory = Memory(root / "data")
            agent.workspace = Workspace(root / "workspace")
            agent.client = SimpleNamespace(responses=FakeResponses())
            result = agent.think()
            self.assertEqual(result["topic"], "Deep ocean ecosystems")
            self.assertEqual(result["next_interest"], "Bioluminescence")
            self.assertEqual(result["action"], "create_note")
            self.assertEqual(agent.memory.recent()[0]["topic"], result["topic"])
            self.assertEqual(agent.workspace.read_text("interests/oceans.md"), "# Deep ocean ecosystems")


if __name__ == "__main__":
    unittest.main()
