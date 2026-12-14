#!/usr/bin/env python3
"""ORION-LCL-002 deterministic synthetic benchmark.

This is a rule-based fixture, not a human-subject study and not an empirical
measurement of deployed AI systems. Run: python run_orion_lcl002.py
"""
import json
import statistics
from pathlib import Path

SEED = 20261214
N_FACTS = 240
ARMS = ("internal_only", "archive", "contextual", "distributed")


def run_arm(task, arm, primary_backend=True):
    i = task["fact_id"]
    truth = f"VALUE_{i:03d}"
    contaminated = task["contaminated"]
    if arm == "internal_only":
        hit = (i % 4 == 0)
        value = truth if hit else None
        return value, value == truth, 0.2, False, False
    if arm == "archive":
        value = f"OLD_{i:03d}" if contaminated else truth
        return value, value == truth, 0.8, False, False
    if arm == "contextual":
        return truth, True, 1.4, True, True
    if arm == "distributed":
        value = truth if primary_backend or i % 5 != 0 else None
        return value, value == truth, 1.7, True, True
    raise ValueError(f"Unknown arm: {arm}")


def summarize(rows):
    n = len(rows)
    return {
        "accuracy_pct": round(100 * sum(r["correct"] for r in rows) / n, 2),
        "unsupported_assertion_pct": round(100 * sum(r["unsupported"] for r in rows) / n, 2),
        "provenance_available_pct": round(100 * sum(r["provenance"] for r in rows) / n, 2),
        "mean_relative_cost": round(statistics.mean(r["cost"] for r in rows), 3),
        "answer_coverage_pct": round(100 * sum(r["answerable"] for r in rows) / n, 2),
    }


def main():
    tasks = [{"fact_id": i, "contaminated": (i % 3 != 0)} for i in range(N_FACTS)]
    summary = {}
    for arm in ARMS:
        rows = []
        for task in tasks:
            value, correct, cost, provenance, source_context = run_arm(task, arm)
            rows.append({"correct": bool(correct), "unsupported": value is not None and not source_context,
                         "provenance": provenance, "cost": cost, "answerable": value is not None})
        summary[arm] = summarize(rows)

    outage_rows = []
    for task in tasks:
        value, correct, _, _, _ = run_arm(task, "distributed", primary_backend=False)
        outage_rows.append({"correct": bool(correct), "answerable": value is not None})
    outage = {
        "accuracy_pct": round(100 * sum(r["correct"] for r in outage_rows) / N_FACTS, 2),
        "answer_coverage_pct": round(100 * sum(r["answerable"] for r in outage_rows) / N_FACTS, 2),
    }

    sensitivity = {}
    for contamination_pct in (0, 25, 50, 75, 100):
        correct = []
        for task in tasks:
            altered = {"fact_id": task["fact_id"],
                       "contaminated": task["fact_id"] / N_FACTS < contamination_pct / 100}
            value, is_correct, *_ = run_arm(altered, "archive")
            correct.append(is_correct)
        sensitivity[str(contamination_pct)] = round(100 * sum(correct) / N_FACTS, 2)

    report = {
        "experiment": "ORION-LCL-002", "run_date": "2026-12-14", "seed": SEED,
        "design": {"facts": N_FACTS, "tasks": N_FACTS, "arms": list(ARMS),
                   "synthetic_only": True,
                   "relative_cost_units": "arbitrary model units; not measured energy or human effort"},
        "summary": summary, "single_backend_outage_distributed_arm": outage,
        "archive_contamination_sensitivity_accuracy_pct": sensitivity,
        "interpretation": "The fixture demonstrates consequences of its specified retrieval rules. It does not estimate real user or deployed-model performance.",
        "limitations": [
            "Arm behavior is specified by benchmark rules; results do not estimate real user or model performance.",
            "The distributed arm is deliberately given provenance checks and an independent mirror; its advantage is a design consequence, not an independently discovered effect.",
            "Cognitive workload, human comprehension, long-term retention, and actual energy use were not measured.",
            "The benchmark uses exact fact retrieval, not open-ended reasoning.",
            "The 240 tasks are deterministic fixtures, not independent human observations."
        ]
    }
    out = Path(__file__).with_name("ORION-LCL-002-RESULTS-2026-12-14.json")
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
