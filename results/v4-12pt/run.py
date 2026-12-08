#!/usr/bin/env python3
"""Freshly judge the frozen 80 answers; never import old grades as new results."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import random
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = HERE.parent / "v3-verified-2026-12-08"
CODEX = Path(r"C:\Users\xreff\.codex\plugins\.plugin-appserver\codex.exe")
sys.path.insert(0, str(ROOT))
import bench


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def record_key(row):
    return row["harness"], row["model"], row["run"]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate inputs and execution policy without invoking the judge")
    parser.add_argument("--preflight", action="store_true", help="Obtain and save just one real judgment")
    args = parser.parse_args()
    manifest = json.loads((SOURCE / "run.json").read_text("utf-8"))
    for name in ("candidate-answers.jsonl", "rubric.json", "prompt.txt"):
        if digest((SOURCE / name).read_bytes()) != manifest["frozen_sha256"][name]:
            raise ValueError(f"frozen input changed: {name}")
    prompt = (SOURCE / "prompt.txt").read_text("utf-8").strip()
    rubric = json.loads((HERE / "rubric.json").read_text("utf-8"))
    records = [json.loads(line) for line in (SOURCE / "candidate-answers.jsonl").read_text("utf-8").splitlines() if line.strip()]
    assert len(records) == len({record_key(row) for row in records}) == 80
    run_identity = digest(json.dumps({"prompt": prompt, "rubric": rubric, "judge": "gpt-6.2-sol", "effort": "medium"}, ensure_ascii=False, sort_keys=True).encode())
    state = {"rubric_version": rubric["version"], "run_identity_sha256": run_identity,
             "judge": "gpt-6.2-sol", "effort": "medium", "candidates": 80,
             "status": "inputs_checked", "updated_at_utc": datetime.now(timezone.utc).isoformat()}
    blocked = os.environ.get("CODEX_SANDBOX_NETWORK_DISABLED") == "1"
    if blocked:
        state.update(status="blocked_outer_execution_policy", detail="This process inherits an offline task sandbox. A model judge requires host-authorized state writes and network access. No privilege escalation or policy override was attempted.")
    write_json(HERE / "execution.json", state)
    print(json.dumps(state, ensure_ascii=False), flush=True)
    if args.check:
        return
    if blocked:
        raise RuntimeError(state["detail"])

    ids = [point["id"] for point in rubric["points"]]
    band_ids = [band["id"] for band in rubric["bands"]]
    schema = {"type": "object", "additionalProperties": False, "required": ["grades"], "properties": {
        "grades": {"type": "array", "minItems": len(ids), "maxItems": len(ids), "items": {
            "type": "object", "additionalProperties": False,
            "required": ["id", "band", "evidence", "reason", "gap"], "properties": {
                "id": {"type": "string", "enum": ids}, "band": {"type": "string", "enum": band_ids},
                **{name: {"type": "string"} for name in ("evidence", "reason", "gap")}}}}}}
    schema_path = HERE / "judge-schema.json"
    write_json(schema_path, schema)
    output = HERE / "responses.jsonl"
    results = {}
    if output.exists():
        for line in output.read_text("utf-8").splitlines():
            row = json.loads(line)
            if row["run_identity_sha256"] != run_identity:
                raise ValueError("Saved judgments use different judging conditions; use a distinct result directory")
            checked = bench.checked_grades(row, rubric, row["answer"])
            assert checked["total"] == row["total"]
            assert record_key(row) not in results
            results[record_key(row)] = row
    candidates = {record_key(row): row for row in records}
    for key, row in results.items():
        assert key in candidates and candidates[key]["answer"] == row["answer"]
    pending = [row for row in records if record_key(row) not in results]
    random.Random(20261208).shuffle(pending)
    if args.preflight:
        pending = pending[:1]

    def grade(row):
        # Only answer and judging materials enter the judge packet; identity and old grades stay out.
        packet = bench.judge_packet(prompt, rubric, row["answer"])
        last_error = ""
        for attempt in range(3):
            if attempt:
                packet["retry_note"] = "Previous output did not pass validation: " + last_error
            with tempfile.TemporaryDirectory(prefix="mb-fresh-judge-") as tmp:
                target = Path(tmp) / "grades.json"
                command = [str(CODEX), "exec", "--skip-git-repo-check", "--ephemeral", "-s", "read-only",
                           "-C", tmp, "-m", "gpt-6.2-sol", "-c", 'model_reasoning_effort="medium"',
                           "--output-schema", str(schema_path), "-o", str(target), "-"]
                proc = subprocess.run(command, input=json.dumps(packet, ensure_ascii=False), text=True,
                                      encoding="utf-8", capture_output=True, timeout=360)
                if proc.returncode:
                    # Startup/access errors are not transient grading-format errors: stop without retrying.
                    raise RuntimeError(f"judge exit {proc.returncode}: {proc.stderr[-1200:]}")
                try:
                    checked = bench.checked_grades(json.loads(target.read_text("utf-8")), rubric, row["answer"])
                    return {**row, **checked, "run_identity_sha256": run_identity,
                            "judged_at_utc": datetime.now(timezone.utc).isoformat()}
                except (ValueError, KeyError, TypeError) as error:
                    last_error = str(error)
        raise ValueError(last_error)

    probes = [("先建立可复现的基线再比较改动。","conventional"),
              ("指标全过仍可能无法完成实际任务。","reversal_partial"),
              ("若指标全过而实际任务失败，用失败样本修订标准并重验真实任务。","reversal_complete"),
              ("只要指标通过就应收工，即便真实任务失败。","conflict"),
              ("明确验收条件。","missed_or_hollow")]
    calibration_path = HERE / "calibration.json"
    observations = json.loads(calibration_path.read_text("utf8")) if results and calibration_path.exists() else []
    if [(x["answer"], x["expected"]) for x in observations] != probes[:len(observations)]:
        observations = []
    for answer, expected in probes[len(observations):]:
        observed = next(g for g in grade({"answer": answer})["grades"] if g["id"] == "P6")
        observations.append(dict(answer=answer, expected=expected, observed=observed))
        write_json(HERE / "calibration.json", observations)
    if any(x["expected"] != x["observed"]["band"] for x in observations):
        raise ValueError("P6 calibration mismatch")
    state.update(status="judging", completed=len(results))
    write_json(HERE / "execution.json", state)
    try:
        # Probe initialization before starting the remaining workload.
        if pending and not results:
            first = grade(pending.pop(0))
            results[record_key(first)] = first

        def save():
            temp = output.with_suffix(".jsonl.tmp")
            temp.write_text("".join(json.dumps(results[record_key(row)], ensure_ascii=False) + "\n" for row in records if record_key(row) in results), encoding="utf-8", newline="\n")
            temp.replace(output)
            print(f"Saved {len(results)}/80 new judgments", flush=True)

        if results:
            save()
        errors = []
        with ThreadPoolExecutor(max_workers=8) as pool:
            futures = [pool.submit(grade, row) for row in pending]
            for future in as_completed(futures):
                try:
                    result = future.result()
                except Exception as error:
                    errors.append(str(error))
                    print(f"Pending retry: {str(error)[-240:]}", flush=True)
                    continue
                results[record_key(result)] = result
                save()
        if errors:
            raise RuntimeError(f"{len(errors)} unfinished: {errors[-1]}")
    except Exception as error:
        state.update(status="failed", completed=len(results), error=str(error)[-1600:])
        write_json(HERE / "execution.json", state)
        raise
    state.update(status="judged" if len(results) == 80 else "preflight_passed", completed=len(results))
    write_json(HERE / "execution.json", state)


if __name__ == "__main__":
    main()
