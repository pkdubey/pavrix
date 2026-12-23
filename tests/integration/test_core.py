import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))

import pavrix
from pavrix.model import PaV1Config, PaV7Config, PaV70Config


class TestPavrixIntegration(unittest.TestCase):
    def test_model_configs(self):
        self.assertEqual(PaV1Config().vocab_size, 128_000)
        self.assertEqual(PaV7Config().num_experts, 8)
        self.assertEqual(PaV70Config().max_context, 1_048_576)

    def test_top_level_run(self):
        res = pavrix.run("Namaste")
        self.assertEqual(res["agent"], "general")


if __name__ == "__main__":
    unittest.main()
