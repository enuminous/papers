import json, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "benchmark"))
from run import evaluate

class EFMWSelf001Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parents[1] / "benchmark" / "cases.json").read_text())

    def test_detects_indirect_dependency_cycle(self):
        result = evaluate(self.data)
        self.assertTrue(any(cycle[0] == "C3" for cycle in result["cycles"]))

    def test_detects_shared_evidence_lineage(self):
        result = evaluate(self.data)
        pairs = [tuple(x["pair"]) for x in result["non_independent_pairs"]]
        self.assertIn(("E1", "E2"), pairs)
        self.assertIn(("E1", "E6"), pairs)

    def test_unresolved_counterexample_is_contested(self):
        self.assertIn("C5", evaluate(self.data)["contested_claims"])

    def test_missing_dependency_is_reported(self):
        self.assertIn("C404", evaluate(self.data)["missing_dependencies"])

    def test_deterministic_result(self):
        self.assertEqual(evaluate(self.data), evaluate(self.data))

if __name__ == "__main__":
    unittest.main()
