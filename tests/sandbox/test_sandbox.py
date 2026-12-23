import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))

from pavrix.tools.executors.shell import execute_shell


class TestSandbox(unittest.TestCase):
    def test_shell_requires_approval(self):
        res = execute_shell("rm -rf /")
        self.assertTrue(res["blocked"])


if __name__ == "__main__":
    unittest.main()
