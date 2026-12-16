import copy
import json
import unittest
from pathlib import Path
from validate_ledger import LedgerError, validate_ledger

FIXTURE = Path(__file__).parents[1] / "examples" / "sample_ledger.json"

class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.claim = self.data["claims"][0]

    def test_valid_sample(self):
        self.assertTrue(validate_ledger(self.data))

    def test_agreement_alone_cannot_promote(self):
        c = copy.deepcopy(self.claim)
        c["history"][0]["evidence_ids"] = []
        with self.assertRaises(LedgerError):
            validate_ledger({"schema_version":"0.1.0","claims":[c]})

    def test_verified_requires_artifact(self):
        c = copy.deepcopy(self.claim)
        c["history"][1]["verification_artifact_ids"] = []
        with self.assertRaises(LedgerError):
            validate_ledger({"schema_version":"0.1.0","claims":[c]})

    def test_corroborated_requires_two_sources(self):
        c = copy.deepcopy(self.claim)
        c["history"] = [{"event_id":"E1","from_status":"ASSERTED","to_status":"CORROBORATED",
                         "reason":"test","evidence_ids":["EV-TEST-001"],
                         "verification_artifact_ids":[],"timestamp":"2026-12-16","actor":"test"}]
        c["status"] = "CORROBORATED"
        with self.assertRaises(LedgerError):
            validate_ledger({"schema_version":"0.1.0","claims":[c]})

    def test_disagreement_is_preserved(self):
        c = copy.deepcopy(self.claim)
        c["status"] = "UNRESOLVED"
        c["history"] = [{"event_id":"E1","from_status":"ASSERTED","to_status":"UNRESOLVED",
                         "reason":"reviewers disagree","evidence_ids":["EV-TEST-001"],
                         "verification_artifact_ids":[],"timestamp":"2026-12-16","actor":"test"}]
        c["assessments"] = [
            {"reviewer_id":"A","disposition":"SUPPORTED","reason":"evidence A"},
            {"reviewer_id":"B","disposition":"CONTRADICTED","reason":"counterexample B"}
        ]
        self.assertTrue(validate_ledger({"schema_version":"0.1.0","claims":[c]}))

    def test_history_cannot_skip_state(self):
        c = copy.deepcopy(self.claim)
        c["history"][1]["from_status"] = "ASSERTED"
        with self.assertRaises(LedgerError):
            validate_ledger({"schema_version":"0.1.0","claims":[c]})

if __name__ == "__main__":
    unittest.main()
