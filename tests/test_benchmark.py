import unittest
from pathlib import Path
from benchmark import evaluate

ROOT = Path(__file__).resolve().parents[1]
class BenchmarkTests(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(evaluate(ROOT/'examples/reference.py','deduplicate')['score'], 1)
    def test_flawed(self):
        self.assertEqual(evaluate(ROOT/'examples/flawed.py','deduplicate')['passed'], 3)
    def test_rolling(self):
        self.assertEqual(evaluate(ROOT/'examples/rolling_reference.py','rolling_mean')['score'], 1)
    def test_missing(self):
        with self.assertRaises(ValueError):
            evaluate(ROOT/'missing.py','deduplicate')

if __name__ == '__main__':
    unittest.main()
