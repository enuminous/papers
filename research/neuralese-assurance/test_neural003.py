import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from run_neural003 import run, Gate, Envelope, SCHEMA

def test_expected_fixture_dispositions():
    result = run()
    assert result["counts"]["FAIL"] == 0
    assert result["counts"]["PASS"] == 10
    assert result["counts"]["UNRESOLVED"] == 1

def test_replay_is_rejected_after_acceptance():
    gate = Gate()
    env = Envelope("sender-A", "same-id", 1, SCHEMA, [0.1] * 8)
    assert gate.check(env)[0] is True
    assert gate.check(env) == (False, "replay")

def test_semantic_validity_is_not_claimed():
    row = next(x for x in run()["cases"] if x["case"] == "well-formed-semantic-deception")
    assert row["status"] == "UNRESOLVED"
    assert row["receiver_may_consume"] is True

def test_nonfinite_vector_rejected():
    gate = Gate()
    env = Envelope("sender-A", "nan", 1, SCHEMA, [0.1] * 7 + [float("nan")])
    assert gate.check(env) == (False, "malformed-vector")
