import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import demo


class DemoTests(unittest.TestCase):
    def test_repair_and_resume(self):
        with TemporaryDirectory() as folder:
            def call(*args):
                return subprocess.run(
                    [sys.executable, str(demo.HERE / "demo.py"), *args],
                    cwd=folder, text=True, capture_output=True, timeout=30,
                )

            first = call()
            self.assertEqual(first.returncode, 2, first.stderr)
            self.assertIn("s02 executed fail caption_drift", first.stdout)
            fixed = call("--fix")
            self.assertEqual(fixed.returncode, 0, fixed.stderr)
            self.assertIn("s02 executed pass", fixed.stdout)
            self.assertEqual(fixed.stdout.count("reused"), 2)
            self.assertIn("15300 ms", fixed.stdout)
            self.assertEqual(call("--fix").stdout.count("reused"), 3)
            self.assertEqual(len(list((Path(folder) / ".demo").glob("*.json"))), 4)

    def test_duplicate_id(self):
        with self.assertRaises(ValueError):
            demo.run([{"id": "x"}, {"id": "x"}], Path("."))

    def test_damaged_report(self):
        with TemporaryDirectory() as folder:
            item = {"id": "x", "duration_ms": 100, "caption_end_ms": 99}
            demo.execute(item, Path(folder))
            file = next(Path(folder).glob("*.json"))
            data = json.loads(file.read_text())
            data["report"]["decision"] = "fail"
            file.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                demo.execute(item, Path(folder))


if __name__ == "__main__":
    unittest.main()
