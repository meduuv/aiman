import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from aiman.config import Settings


class ConfigTests(unittest.TestCase):
    def test_defaults_workspace_to_desktop(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            values = {
                "XAI_API_KEY": "test-key",
                "AIMAN_HOME": str(home / "Desktop" / "AI-man"),
            }
            with patch.dict(os.environ, values, clear=True):
                settings = Settings.load()
            self.assertEqual(settings.workspace_dir, home / "Desktop" / "AI-man" / "workspace")
            self.assertEqual(settings.cycle_interval, 45)

    def test_rejects_too_short_cycle_interval(self):
        with patch.dict(os.environ, {"XAI_API_KEY": "test-key", "AIMAN_CYCLE_INTERVAL": "1"}, clear=True):
            with self.assertRaises(ValueError):
                Settings.load()


if __name__ == "__main__":
    unittest.main()
