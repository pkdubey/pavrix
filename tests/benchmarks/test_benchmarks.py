import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))

from pavrix.eval import hindi_mmlu, mmlu, score_predictions, swe_bench


class TestBenchmarks(unittest.TestCase):
    def test_benchmark_names(self):
        self.assertEqual(mmlu.BENCHMARK_NAME, "mmlu")
        self.assertEqual(hindi_mmlu.BENCHMARK_NAME, "hindi_mmlu")
        self.assertEqual(swe_bench.BENCHMARK_NAME, "swe_bench_verified")
        self.assertAlmostEqual(score_predictions(["a", "b"], ["a", "c"]), 0.5)


if __name__ == "__main__":
    unittest.main()
