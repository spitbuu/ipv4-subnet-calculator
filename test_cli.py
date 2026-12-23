import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("subnet.py")


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True, text=True, check=False,
        )

    def test_json_output(self):
        result = self.run_cli("192.168.1.25/24")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["network"], "192.168.1.0")
        self.assertEqual(data["wildcard"], "0.0.0.255")
        self.assertEqual(data["usable_addresses"], 254)

    def test_invalid_input_exits_with_error(self):
        for value in ("bad", "::1/128", "192.168.1.1/33"):
            with self.subTest(value=value):
                result = self.run_cli(value)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("error:", result.stderr)

    def test_missing_argument(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
