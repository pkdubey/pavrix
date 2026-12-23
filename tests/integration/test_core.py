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
        self.assertIn("Namaste", res["response"])

        py_res = pavrix.run("what is python")
        self.assertIn("Guido van Rossum", py_res["response"])

        math_res = pavrix.run("what is 25 * 48")
        self.assertIn("1200", math_res["response"])

        ga = pavrix.GeneralAgent()
        ga.teach("bharat", "India is a sovereign nation.")
        self.assertIn("sovereign", ga.run("Tell me about bharat")["response"])

        rev = pavrix.run("reverse string in python")
        self.assertIn("s[::-1]", rev["response"])
        pal = pavrix.run("panidrome no")
        self.assertIn("is_palindrome", pal["response"])
        php_fib = pavrix.run("write a program in fabnocci series in php")
        self.assertIn("<?php", php_fib["response"])
        self.assertIn("fibonacci", php_fib["response"])
        self.assertEqual(pavrix.auto_route_agent("Design 8-bit adder in Verilog"), "chip")


if __name__ == "__main__":
    unittest.main()
