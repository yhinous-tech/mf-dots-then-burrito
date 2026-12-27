import os
import subprocess
import sys
import tempfile
import unittest


EXPECTED_LINE = "I was halfway through a lukewarm burrito when your dots vanished\u2014now I'm rereading my last text like a crime scene."
MAIN_PY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "main.py")


class TestEntry(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.output_dir = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def run_main(self):
        env = os.environ.copy()
        env["MAKEFUN_OUTPUT_DIR"] = self.output_dir
        return subprocess.run(
            [sys.executable, MAIN_PY],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def entry_path(self):
        return os.path.join(self.output_dir, "entry.txt")

    def read_entry(self):
        with open(self.entry_path(), encoding="utf-8") as f:
            return f.read()

    def test_entry_matches_required_line_plus_single_newline(self):
        result = self.run_main()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.read_entry(), EXPECTED_LINE + "\n")

    def test_line_is_at_most_140_characters(self):
        self.assertLessEqual(len(EXPECTED_LINE), 140)

    def test_second_run_overwrites_file_cleanly(self):
        first = self.run_main()
        self.assertEqual(first.returncode, 0, first.stderr)
        with open(self.entry_path(), "a", encoding="utf-8") as f:
            f.write("stale trailing content\n")
        second = self.run_main()
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(self.read_entry(), EXPECTED_LINE + "\n")


if __name__ == "__main__":
    unittest.main()
