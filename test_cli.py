"""Exercise the CLI against a working example."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CommandTest(unittest.TestCase):
    def test_example(self):
        files = {'events.jsonl': '{"id": 1, "ready": 1}\n{"id": 2, "ready": true}\n'}
        cli = Path(__file__).resolve().with_name("cli.py")
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            for name, content in files.items():
                path = workspace / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
            result = subprocess.run(
                [sys.executable, str(cli), *['events.jsonl', 'ready', 'true']],
                cwd=workspace,
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, '{"id": 2, "ready": true}\n')


if __name__ == "__main__":
    unittest.main()
