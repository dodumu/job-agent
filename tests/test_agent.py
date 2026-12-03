import tempfile
import unittest
from pathlib import Path

from agent import run_agent, run_tool


class AgentTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "adverts").mkdir()

    def test_cannot_read_other_files(self):
        result = run_tool("read_advert", {"name": "../secret.txt"}, self.root)
        self.assertEqual(result, "Error: unknown advert.")

    def test_loop_runs_tool_then_finishes(self):
        replies = iter([
            {"stop_reason": "tool_use", "content": [
                {"type": "tool_use", "id": "1", "name": "save_report", "input": {"content": "# Report"}}]},
            {"stop_reason": "end_turn", "content": [{"type": "text", "text": "Done"}]},
        ])
        answer = run_agent("go", model=lambda messages: next(replies), root=self.root)
        self.assertEqual(answer, "Done")
        self.assertEqual((self.root / "report.md").read_text(), "# Report")

    def test_stops_after_too_many_steps(self):
        forever = {"stop_reason": "tool_use", "content": [
            {"type": "tool_use", "id": "1", "name": "list_adverts", "input": {}}]}
        with self.assertRaises(RuntimeError):
            run_agent("go", model=lambda messages: forever, root=self.root)


if __name__ == "__main__":
    unittest.main()
