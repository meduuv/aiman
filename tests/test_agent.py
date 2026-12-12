import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from aiman.agent import Agent
from aiman.memory import Memory


class FakeResponses:
    def create(self, **kwargs):
        return SimpleNamespace(
            output_text='{"topic":"Deep ocean ecosystems","reflection":"Explore how deep-sea organisms adapt to pressure and darkness.","curiosity":0.86,"mood":"curious","next_interest":"Bioluminescence"}'
        )


class AgentTests(unittest.TestCase):
    def test_think_persists_grok_reflection(self):
        with tempfile.TemporaryDirectory() as directory:
            agent = Agent.__new__(Agent)
            agent.settings = SimpleNamespace(model="grok-4.7")
            agent.memory = Memory(Path(directory))
            agent.client = SimpleNamespace(responses=FakeResponses())
            result = agent.think()
            self.assertEqual(result["topic"], "Deep ocean ecosystems")
            self.assertEqual(result["next_interest"], "Bioluminescence")
            self.assertEqual(agent.memory.recent()[0]["topic"], result["topic"])


if __name__ == "__main__":
    unittest.main()
