import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))

from pavrix.data.indic_normalize import normalize_indic
from pavrix.reasoning.confidence import estimate_confidence


class TestMemoryAndReasoning(unittest.TestCase):
    def test_indic_normalization(self):
        self.assertEqual(normalize_indic("भारत"), "भारत")

    def test_confidence(self):
        self.assertAlmostEqual(estimate_confidence([0.8, 1.0]), 0.9)


if __name__ == "__main__":
    unittest.main()
