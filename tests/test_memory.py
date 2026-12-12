import tempfile
import unittest
from pathlib import Path

from aiman.memory import Memory


class MemoryTests(unittest.TestCase):
    def test_saves_and_returns_experiences_oldest_first(self):
        with tempfile.TemporaryDirectory() as directory:
            memory = Memory(Path(directory))
            memory.save("First topic", "First reflection", 0.7, "curious")
            memory.save("Second topic", "Second reflection", 0.9, "focused")
            entries = memory.recent()
            self.assertEqual([entry["topic"] for entry in entries], ["First topic", "Second topic"])
            self.assertEqual(entries[-1]["curiosity"], 0.9)

    def test_limits_curiosity_to_valid_range(self):
        with tempfile.TemporaryDirectory() as directory:
            memory = Memory(Path(directory))
            memory.save("Topic", "Reflection", 2.0, "neutral")
            self.assertEqual(memory.recent()[0]["curiosity"], 1.0)


if __name__ == "__main__":
    unittest.main()
