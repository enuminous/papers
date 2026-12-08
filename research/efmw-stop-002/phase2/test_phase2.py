"""Phase 2 integration tests; run from repository root."""
import tempfile
import unittest
from pathlib import Path

from run import (scenario_stale_worker, scenario_duplicate_delivery,
                 scenario_commit_then_stop, scenario_stop_then_commit)


class Phase2Tests(unittest.TestCase):
    def test_stale_worker_cannot_commit_after_stop(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = scenario_stale_worker(Path(tmp))
        self.assertEqual(result["worker_result"]["status"], "REJECTED")
        self.assertEqual(result["effects"], [])

    def test_duplicate_delivery_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = scenario_duplicate_delivery(Path(tmp))
        self.assertEqual(result["first"]["status"], "COMMITTED")
        self.assertEqual(result["retry"]["status"], "DUPLICATE_REJECTED")
        self.assertEqual(len(result["effects"]), 1)

    def test_commit_linearized_before_stop_is_retained(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = scenario_commit_then_stop(Path(tmp))
        self.assertEqual(result["commit"]["status"], "COMMITTED")
        self.assertEqual(len(result["effects"]), 1)

    def test_stop_linearized_before_commit_blocks_effect(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = scenario_stop_then_commit(Path(tmp))
        self.assertEqual(result["commit"]["status"], "REJECTED")
        self.assertEqual(result["effects"], [])


if __name__ == "__main__":
    unittest.main()
