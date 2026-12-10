import subprocess
import sys
import unittest
from pathlib import Path

from src.app import farewell, greet


class GreetingFunctionTests(unittest.TestCase):
    def test_greet_with_name(self):
        self.assertEqual(greet("Ada"), "Welcome, Ada!")

    def test_greet_with_empty_name(self):
        self.assertEqual(greet(""), "Welcome, !")

    def test_farewell_with_name(self):
        self.assertEqual(farewell("Ada"), "Goodbye, Ada!")

    def test_farewell_with_empty_name(self):
        self.assertEqual(farewell(""), "Goodbye, !")


class CommandLineTests(unittest.TestCase):
    def run_app(self, *args):
        app_path = Path(__file__).resolve().parents[1] / "src" / "app.py"
        return subprocess.run(
            [sys.executable, str(app_path), *args],
            check=True,
            capture_output=True,
            text=True,
        )

    def test_default_name(self):
        result = self.run_app()
        self.assertEqual(
            result.stdout,
            "Welcome, Git Workflow Learner!\nGoodbye, Git Workflow Learner!\n",
        )

    def test_custom_name(self):
        result = self.run_app("Ada")
        self.assertEqual(result.stdout, "Welcome, Ada!\nGoodbye, Ada!\n")


if __name__ == "__main__":
    unittest.main()
