import tempfile
import unittest
from pathlib import Path

from aiman.workspace import Workspace


class WorkspaceTests(unittest.TestCase):
    def test_writes_reads_and_lists_notes(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Workspace(Path(directory))
            workspace.write_note("research/idea.md", "A useful idea")
            self.assertEqual(workspace.read_text("research/idea.md"), "A useful idea")
            self.assertEqual(workspace.list_files(), ["research/idea.md"])

    def test_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Workspace(Path(directory) / "workspace")
            with self.assertRaises(ValueError):
                workspace.write_note("../outside.txt", "blocked")

    def test_rejects_non_text_extensions(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Workspace(Path(directory))
            with self.assertRaises(ValueError):
                workspace.write_note("run.exe", "not executable")


if __name__ == "__main__":
    unittest.main()
