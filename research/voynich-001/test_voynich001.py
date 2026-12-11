import unittest
from voynich001 import parse, entropy, mutual_information, analyse


class Voynich001Tests(unittest.TestCase):
    def test_parser_preserves_line_and_folio(self):
        text = "<f1r> <! $Q=A>\n<f1r.1,@P0> fachys.ykal.ar\n<f1r.2,+P0> shol.shory"
        rows = parse(text)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["folio"], "f1r")
        self.assertEqual(rows[0]["words"], ["fachys", "ykal", "ar"])

    def test_entropy_bounds(self):
        self.assertAlmostEqual(entropy({"a": 2, "b": 2}), 1.0)
        self.assertAlmostEqual(entropy({"a": 4}), 0.0)

    def test_mutual_information_identity(self):
        xs = ["a", "b", "a", "b"]
        ys = ["x", "y", "x", "y"]
        self.assertAlmostEqual(mutual_information(xs, ys), 1.0)

    def test_report_counts(self):
        rows = parse("<f1r.1,@P0> fachys.ykal.ar\n<f1r.2,+P0> shol.shory")
        result = analyse(rows)
        self.assertEqual(result["lines"], 2)
        self.assertEqual(result["tokens"], 5)
        self.assertEqual(result["folios"], 1)


if __name__ == "__main__":
    unittest.main()
