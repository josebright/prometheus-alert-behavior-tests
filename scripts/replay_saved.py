#!/usr/bin/env python3
"""Re-score the archived cohort with the frozen local scorer."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
DIMENSIONS = ("response_format", "syntax", "structural_contract", "metadata",
              "required_identity", "behavioral")


def read(path):
    return json.loads((ROOT / path).read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification")
    args = parser.parse_args()
    slots = read("slots.json")
    planned = read("collection/slots.json")["slots"]
    if [(r["slot"], r["task"]) for r in slots] != [(r["slot_id"], r["task"]) for r in planned]:
        raise ValueError("Slot assignment differs from the original plan")
    missing = [r["slot"] for r in slots if r["candidate"] is None]
    if len(slots) != 18 or missing != ["R03-G02"]:
        raise ValueError("Unexpected cohort")
    from score_candidate import score
    run = args.output.resolve() / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    run.mkdir(parents=True, exist_ok=False)
    totals = defaultdict(Counter)
    by_task = defaultdict(Counter)
    usage = Counter()
    costs = defaultdict(Decimal)
    results = []
    differences = []
    for row in slots:
        sid, task = row["slot"], row["task"]
        if row["candidate"] is None:
            if row["status"] != "completion_unknown_after_interruption" or row["score"] is not None:
                raise ValueError("Interrupted slot status mismatch")
            results.append(dict(slot=sid, task=task, status=row["status"], outcomes=None))
            continue
        candidate = ROOT / row["candidate"]
        historical = read(row["score"])
        digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
        if digest != row["sha256"] or digest != historical["candidate_sha256"]:
            raise ValueError(f"{sid} candidate hash mismatch")
        record, actual = score(task, candidate, run / sid)
        outcomes = actual["outcomes"]
        for dim in DIMENSIONS:
            totals[dim][outcomes[dim]] += 1
        by_task[task][actual["overall"]] += 1
        accounting = read(f"history/slots/{sid}/analysis.json")["accounting"]
        for field in ("input_tokens", "output_tokens", "total_tokens"):
            usage[field] += accounting["usage"][field]
        costs[row["phase"]] += Decimal(accounting["estimated_api_cost_usd"])
        if (actual["exit_code"] != historical["exit_code"] or outcomes != historical["outcomes"]
                or actual["input_sha256"] != historical["input_sha256"]):
            differences.append(sid)
        results.append(dict(slot=sid, task=task, status=actual["overall"], outcomes=outcomes,
                            record=str(record.relative_to(run))))
    summary = dict(slots=results, dimensions=totals, by_task=by_task, saved=len(slots)-len(missing),
                   usage=usage, known_cost_usd={k:str(v) for k,v in costs.items()},
                   unknown_reserve_usd=read("history/20261105T195634.925879Z/summary.json")["combined_unknown_reserve_usd"],
                   discrepancies=differences)
    (run / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(run / "summary.json")
    print(json.dumps(totals, sort_keys=True))
    return 2 if differences else 0


if __name__ == "__main__":
    sys.exit(main())
