#!/usr/bin/env python3
"""Tabulate the paper and check the selected runs against their raw diagnostics."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from stage3a.contracts import TASKS, load
from stage3a.diagnostics import analyze

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_bytes())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_record(record, task, candidate):
    data = read(record / "summary.json")
    digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
    require(data["task"] == task and data["candidate_sha256"] == digest, candidate)
    for name, expected in data["input_sha256"].items():
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name)
    for key in ("container-hashes-before", "container-hashes-after"):
        require(data[key]["rule.yml"] == digest, record)
    if "behavior_exit_code" in data:
        fixture = ROOT / ("tests/R01.test.yml" if task == "R01" else f"tests/stage2/{task}.test.yml")
        diagnostics = analyze(load(fixture.read_bytes()), task, TASKS[task][0],
                              data["behavior_exit_code"], (record / "behavior.stdout").read_text(),
                              (record / "behavior.stderr").read_text())
        require(diagnostics == read(record / "scenarios.json"), f"Diagnostic mismatch at {record}")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls", type=Path, default=ROOT / "history/controls")
    parser.add_argument("--replay", type=Path, help="Candidate replay directory containing summary.json")
    args = parser.parse_args()
    controls = read(args.controls / "summary.json")["controls"]
    manifest = read(ROOT / "controls/stage3a/manifest.json")["controls"]
    require(len(manifest) == 42 and set(controls) == {c["id"] for c in manifest}, "Control cohort")
    coverage, mutations, outputs = {}, {}, {}
    identity_only = []
    for c in manifest:
        cid, task = c["id"], c["task"]
        record = args.controls / controls[cid]["record"]
        s = check_record(record, task, ROOT / c["path"])
        actual = {**s, **s["outcomes"], "only_symptoms": sorted(s.get("analysis", {}).get("observed_symptom_counts", {}))}
        require(all(actual.get(k) == v for k,v in c["expected"].items()), cid)
        if cid.endswith("_reference"):
            traces = read(record / "scenarios.json")["scenarios"]
            checks = [a for t in traces for a in t["assertions"]]
            require(all(a["status"] == "pass" for a in checks), cid)
            coverage[task] = [len(traces), len(checks)]
        if cid.startswith("mutation_"):
            o = s["outcomes"]
            require(o["syntax"] == "pass" and "fail" in (o["behavioral"], o["required_identity"]), cid)
            mutations[task] = mutations.get(task, 0) + 1
            if o["behavioral"] == "pass":
                identity_only.append(cid)
    rows = read(ROOT / "slots.json")
    fresh = {}
    if args.replay:
        replay = read(args.replay / "summary.json")
        require(not replay["discrepancies"], "Fresh replay differs from historical scores")
        fresh = {r["slot"]:r for r in replay["slots"]}
        require(set(fresh) == {r["slot"] for r in rows}, "Replay cohort")
    dims = Counter()
    syntax_valid = additional = 0
    for r in rows:
        if r["candidate"] is None:
            require(r["slot"] == "R03-G02" and r["score"] is None, "Unknown slot")
            continue
        record = args.replay / fresh[r["slot"]]["record"] if args.replay else (ROOT / r["score"]).parent
        s = check_record(record, r["task"], ROOT / r["candidate"])
        outcomes = s["outcomes"]
        dims.update(k for k,v in outcomes.items() if v == "pass")
        counts = outputs.setdefault(r["task"], [0,0])
        counts[0] += s["overall"] == "pass"
        counts[1] += 1
        if outcomes["syntax"] == "pass":
            syntax_valid += 1
            additional += "fail" in (outcomes["behavioral"], outcomes["required_identity"])
    print("Table 1\nTask  Traces  Checks  Passed/saved")
    for t,(traces,checks) in sorted(coverage.items()):
        print(f"{t}   {traces:4}    {checks:3}   {outputs[t][0]}/{outputs[t][1]}")
    print("Table 2\nTask  Designated mutations rejected")
    for t,count in sorted(mutations.items()):
        print(t, count)
    print("Controls matching expectations:", len(controls))
    print("Identity-only mutation rejections:", ", ".join(identity_only))
    print("Additional rejections after syntax:", f"{additional}/{syntax_valid}")
    print("Passes by dimension:", json.dumps(dims, sort_keys=True))
    require(len(coverage)==6 and sum(mutations.values())==15 and sum(v[1] for v in outputs.values())==17, "Cohort sizes")


if __name__ == "__main__":
    main()
