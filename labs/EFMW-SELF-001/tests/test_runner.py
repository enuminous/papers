import json, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "benchmark"))
from run import evaluate

class HardenedEvaluatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parents[1] / "benchmark" / "cases.json").read_text())

    def test_original_cycle_and_shared_lineage(self):
        r = evaluate(self.data)
        self.assertTrue(r["claim_cycles"])
        pairs = [tuple(x["pair"]) for x in r["non_independent_pairs"]]
        self.assertIn(("E1", "E2"), pairs)
        self.assertIn(("E1", "E6"), pairs)

    def test_missing_dependency_maps_to_claim(self):
        d = json.loads(json.dumps(self.data))
        d["claims"][0]["depends_on"] = ["NOPE"]
        self.assertIn({"claim_id":"C1","dependency_id":"NOPE"}, evaluate(d)["missing_dependencies"])

    def test_missing_claim_evidence_detected(self):
        d = json.loads(json.dumps(self.data))
        d["claims"][0]["evidence"] = ["GHOST"]
        self.assertIn({"claim_id":"C1","evidence_id":"GHOST"}, evaluate(d)["missing_claim_evidence"])

    def test_missing_parent_evidence_detected(self):
        d = json.loads(json.dumps(self.data))
        d["evidence"][0]["parent_evidence"] = ["GHOST"]
        self.assertIn({"evidence_id":"E1","parent_id":"GHOST"}, evaluate(d)["missing_parent_evidence"])

    def test_evidence_cycle_reported_and_terminates(self):
        d = json.loads(json.dumps(self.data))
        d["evidence"][0]["parent_evidence"] = ["E2"]
        r = evaluate(d)
        self.assertTrue(r["evidence_cycles"])

    def test_unjustified_rejection_remains_contested(self):
        d = json.loads(json.dumps(self.data))
        d["counterexamples"][0]["disposition"] = "rejected"
        r = evaluate(d)
        self.assertIn("C5", r["contested_claims"])
        self.assertIn("audit_error", r["counterexamples"][0])

    def test_complete_rejection_is_audited_not_contested(self):
        d = json.loads(json.dumps(self.data))
        d["counterexamples"][0].update({
            "disposition":"rejected", "rationale":"Contradicted by controlled replication.",
            "reviewer":"independent-reviewer", "timestamp":"2026-12-28T12:00:00Z",
            "supporting_evidence":["E6"]})
        self.assertNotIn("C5", evaluate(d)["contested_claims"])

    def test_duplicate_claim_ids_rejected(self):
        d = json.loads(json.dumps(self.data))
        d["claims"].append(dict(d["claims"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate claim ids"):
            evaluate(d)

    def test_duplicate_evidence_ids_rejected(self):
        d = json.loads(json.dumps(self.data))
        d["evidence"].append(dict(d["evidence"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate evidence ids"):
            evaluate(d)

    def test_deterministic(self):
        self.assertEqual(evaluate(self.data), evaluate(self.data))

if __name__ == "__main__":
    unittest.main()
