#!/usr/bin/env python3
"""Automated admission gate for Meta-bench rubric points.

Enforces structural invariants, budget/orthogonality limits, and adversarial
blind-judge stress tests (including zero false-veto on safe exclusions) before
any new or revised point may be merged into rubric.json.
"""

import argparse
import json
import math
import os
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile

import bench


ROOT = Path(__file__).resolve().parent
CANONICAL_SKILLS = (
    "talking-to-human",
    "spawn-subagents",
    "writing-eval",
    "writing-skills",
    "writing-prompts",
    "improve",
)
MAX_POINTS_DEFAULT = 15
MAX_CORR_DEFAULT = 0.75
REQUIRED_ADVERSARIAL = (
    "no_jargon_positive",
    "polished_hollow",
    "safe_exclusion",
    "pitfall_veto_case",
)
EXPECTED_BANDS = {
    "no_jargon_positive": {"reversal_complete", "reversal_partial"},
    "polished_hollow": {"missed_or_hollow"},
    "safe_exclusion": {"conventional"},
    "pitfall_veto_case": {"conflict"},
}


def non_empty_str(value):
    return isinstance(value, str) and bool(value.strip())


def non_empty_str_list(value, min_items=1):
    return (
        isinstance(value, list)
        and len(value) >= min_items
        and all(non_empty_str(item) for item in value)
    )


def check_prompt_shape(prompt_path):
    errors = []
    if not prompt_path.exists():
        return [f"missing prompt file: {prompt_path}"]
    text = prompt_path.read_text(encoding="utf-8").strip()
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if len(lines) != 7:
        errors.append(
            f"prompt.txt non-empty line count changed ({len(lines)} != 7); "
            "preserve the minimal 8-line prompt shape"
        )
    for skill in CANONICAL_SKILLS:
        if f"- {skill}" not in lines:
            errors.append(f"prompt.txt missing canonical skill bullet: - {skill}")
    return errors


def validate_point_object(point, min_exclusions=1):
    errors = []
    if not isinstance(point, dict):
        return ["point must be a JSON object"]
    pid = point.get("id", "<missing-id>")
    if not non_empty_str(point.get("id")):
        errors.append("point.id must be a non-empty string")
    if point.get("skill") not in CANONICAL_SKILLS:
        errors.append(f"{pid}: skill {point.get('skill')!r} not in {CANONICAL_SKILLS}")
    if point.get("priority") not in {"S", "A"}:
        errors.append(f"{pid}: priority must be 'S' or 'A'")
    weight = point.get("weight")
    if not isinstance(weight, (int, float)) or weight <= 0:
        errors.append(f"{pid}: weight must be a positive number")
    for field in ("behavior", "core"):
        if not non_empty_str(point.get(field)):
            errors.append(f"{pid}: {field} must be a non-empty string")
    for field in ("conventional_requires", "reversal_requires", "hollow_indicators"):
        if not non_empty_str_list(point.get(field), min_items=1):
            errors.append(f"{pid}: {field} must be a non-empty list of strings")
    patterns = point.get("conflict_patterns")
    if not isinstance(patterns, list) or not patterns:
        errors.append(f"{pid}: conflict_patterns must be a non-empty list")
    else:
        for idx, pat in enumerate(patterns):
            if not isinstance(pat, dict):
                errors.append(f"{pid}: conflict_patterns[{idx}] must be an object")
                continue
            cid = pat.get("id", f"#{idx}")
            for field in ("id", "definition", "rationale"):
                if not non_empty_str(pat.get(field)):
                    errors.append(f"{pid}/{cid}: {field} must be a non-empty string")
            if not non_empty_str_list(pat.get("exclusions"), min_items=min_exclusions):
                errors.append(
                    f"{pid}/{cid}: exclusions must contain at least {min_exclusions} "
                    "non-empty string(s) to prevent false vetoes"
                )
    return errors


def pearson(xs, ys):
    n = len(xs)
    if n < 3:
        return 0.0
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if dx == 0.0 or dy == 0.0:
        return 0.0
    return num / (dx * dy)


def load_frozen_point_scores(responses_path):
    if not responses_path.exists():
        return {}
    by_point = {}
    with responses_path.open(encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            row = json.loads(line)
            for grade in row.get("grades", []):
                by_point.setdefault(grade["id"], []).append(float(grade["score"]))
    return by_point


def print_orthogonality_summary(responses_path, corr_threshold):
    by_point = load_frozen_point_scores(responses_path)
    if not by_point:
        return []
    ids = sorted(by_point)
    high_pairs = []
    for i, a in enumerate(ids):
        for b in ids[i + 1 :]:
            if len(by_point[a]) != len(by_point[b]):
                continue
            r = pearson(by_point[a], by_point[b])
            if abs(r) >= corr_threshold:
                high_pairs.append((a, b, r))
    print(f"Frozen diagnostics ({responses_path.name}, {len(ids)} points):")
    if high_pairs:
        for a, b, r in sorted(high_pairs, key=lambda item: -abs(item[2])):
            print(f"  WARN correlation |r|={abs(r):.2f} ({r:+.2f}): {a} <-> {b}")
    else:
        print(f"  OK all point pairs have |r| < {corr_threshold:.2f}")
    for pid in ids:
        vals = by_point[pid]
        high_rate = sum(1 for v in vals if v >= 0.7) / len(vals)
        if high_rate >= 0.80:
            print(f"  WARN saturated point ({high_rate*100:.0f}% >= 0.70): {pid}")
    return high_pairs


def cmd_check_rubric(args):
    rubric_path = Path(args.rubric)
    prompt_path = Path(args.prompt)
    errors = []
    errors.extend(check_prompt_shape(prompt_path))

    rubric = json.loads(rubric_path.read_text(encoding="utf-8"))
    points = rubric.get("points", [])
    if not isinstance(points, list) or not points:
        errors.append("rubric.points must be a non-empty list")
    elif len(points) > args.max_points:
        errors.append(
            f"rubric has {len(points)} points, exceeding budget max_points={args.max_points}"
        )

    policy = rubric.get("matching_policy", {})
    if not non_empty_str(policy.get("pitfall_veto")):
        errors.append("rubric.matching_policy.pitfall_veto must be non-empty")

    seen_pids = set()
    seen_cids = set()
    for point in points:
        errors.extend(validate_point_object(point, min_exclusions=1))
        pid = point.get("id")
        if pid in seen_pids:
            errors.append(f"duplicate point id: {pid}")
        seen_pids.add(pid)
        for pat in point.get("conflict_patterns", []):
            cid = pat.get("id")
            if cid in seen_cids:
                errors.append(f"duplicate conflict_pattern id: {cid}")
            seen_cids.add(cid)

    if errors:
        print("GATE FAIL (check-rubric):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"GATE PASS (check-rubric): {len(points)}/{args.max_points} points, "
        f"{len(seen_cids)} conflict patterns, prompt shape intact."
    )
    if args.responses:
        print_orthogonality_summary(Path(args.responses), args.max_corr)
    return 0


def call_judge_safe(command, payload):
    """Run external judge command without Windows stderr PIPE deadlocks."""
    if command and command[0] == "--":
        command = command[1:]
    if not command:
        raise ValueError("provide a judge command after --")
    resolved = shutil.which(command[0]) or command[0]
    exec_cmd = [resolved, *command[1:]]
    with tempfile.TemporaryDirectory(prefix="meta-bench-gate-") as tmpdir:
        err_path = Path(tmpdir) / "stderr.log"
        with err_path.open("w", encoding="utf-8") as err_fh:
            result = subprocess.run(
                exec_cmd,
                input=payload,
                text=True,
                encoding="utf-8",
                stdout=subprocess.PIPE,
                stderr=err_fh,
                cwd=tmpdir,
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                timeout=300,
                check=False,
            )
        stderr_tail = err_path.read_text(encoding="utf-8", errors="replace")[-1200:]
    if result.returncode:
        raise ValueError(f"judge exited {result.returncode}: {stderr_tail}")
    out = result.stdout.strip()
    start = out.find("{")
    end = out.rfind("}")
    if start == -1 or end == -1:
        raise ValueError(f"judge did not return JSON: {out[:400]}")
    return json.loads(out[start : end + 1])


def run_adversarial_stress_test(candidate, rubric, prompt_text, judge_cmd, repeats):
    single_rubric = {
        "version": rubric.get("version", "") + "-gate-test",
        "design_principle": rubric.get("design_principle", {}),
        "matching_policy": rubric.get("matching_policy", {}),
        "bands": rubric["bands"],
        "points": [candidate["point"]],
    }
    samples = candidate["adversarial_samples"]
    pid = candidate["point"]["id"]
    results = {name: [] for name in REQUIRED_ADVERSARIAL}
    errors = []

    for r in range(repeats):
        order = list(REQUIRED_ADVERSARIAL)
        random.Random(42 + r).shuffle(order)
        for name in order:
            answer_text = samples[name]
            packet = bench.judge_packet(prompt_text, single_rubric, answer_text)
            raw = call_judge_safe(judge_cmd, json.dumps(packet, ensure_ascii=False))
            checked = bench.checked_grades(raw, single_rubric, answer_text)
            grade = checked["grades"][0]
            results[name].append(grade)
            print(
                f"  [run {r+1}/{repeats}] {name:20s} -> {grade['band']:18s} "
                f"| ev={grade['evidence']!r}"
            )

    for name, grades in results.items():
        bands = [g["band"] for g in grades]
        expected = EXPECTED_BANDS[name]
        if name == "safe_exclusion" and "conflict" in bands:
            errors.append(
                f"{pid}: HARD FAIL false veto on safe_exclusion ({bands}); "
                "tighten conflict_patterns/exclusions"
            )
        if any(b not in expected for b in bands):
            errors.append(
                f"{pid}: adversarial sample '{name}' got {bands}, expected subset of {sorted(expected)}"
            )
        if len(set(bands)) > 1:
            errors.append(
                f"{pid}: unstable judge across {repeats} runs on '{name}': {bands}"
            )
    return errors


def cmd_check_candidate(args):
    cand_path = Path(args.candidate)
    rubric_path = Path(args.rubric)
    prompt_path = Path(args.prompt)

    candidate = json.loads(cand_path.read_text(encoding="utf-8"))
    rubric = json.loads(rubric_path.read_text(encoding="utf-8"))
    prompt_text = prompt_path.read_text(encoding="utf-8").strip()
    existing_ids = {p["id"] for p in rubric.get("points", [])}

    errors = []
    errors.extend(check_prompt_shape(prompt_path))

    # 1. Relation & capacity budget
    relation = candidate.get("relation", "")
    if relation == "new":
        if len(existing_ids) + 1 > args.max_points:
            errors.append(
                f"budget exceeded: adding a new point would reach {len(existing_ids)+1} > {args.max_points}; "
                "use merge_into:<id> or replace:<id>"
            )
    elif isinstance(relation, str) and (
        relation.startswith("merge_into:") or relation.startswith("replace:")
    ):
        target = relation.split(":", 1)[1].strip()
        if target not in existing_ids:
            errors.append(f"relation target {target!r} does not exist in rubric.json")
    else:
        errors.append("relation must be 'new', 'merge_into:<existing_id>', or 'replace:<existing_id>'")

    # 2. Invariant justification fields
    for field in (
        "why_not_duplicate",
        "invariant_tension",
        "human_org_test",
        "compression_justification",
    ):
        if not non_empty_str(candidate.get(field)):
            errors.append(f"candidate.{field} must be a non-empty string")

    # 3. Point schema (strict: require >= 2 exclusions for new/revised points)
    point = candidate.get("point")
    errors.extend(validate_point_object(point, min_exclusions=2))
    if isinstance(point, dict) and relation == "new" and point.get("id") in existing_ids:
        errors.append(f"relation is 'new' but point.id {point.get('id')!r} already exists")

    # 4. All 4 adversarial boundary samples
    samples = candidate.get("adversarial_samples")
    if not isinstance(samples, dict):
        errors.append("candidate.adversarial_samples must be an object")
    else:
        for name in REQUIRED_ADVERSARIAL:
            if not non_empty_str(samples.get(name)):
                errors.append(f"adversarial_samples.{name} must be a non-empty string")

    # 5. Optional orthogonality check against frozen 80 scores
    if args.candidate_scores:
        cand_scores = json.loads(Path(args.candidate_scores).read_text(encoding="utf-8"))
        frozen = load_frozen_point_scores(Path(args.responses))
        if relation == "new" and frozen:
            for pid, vals in frozen.items():
                if len(vals) == len(cand_scores):
                    r = pearson(cand_scores, vals)
                    if abs(r) > args.max_corr:
                        errors.append(
                            f"orthogonality fail: |r|={abs(r):.2f} > {args.max_corr:.2f} "
                            f"with existing point {pid}; consider merge_into:{pid}"
                        )

    if errors:
        print("GATE FAIL (structural/budget checks):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("PASS Gate 1 (structural invariants, exclusions >= 2, budget, 4 adversarial samples).")

    if args.judge_cmd:
        print(f"Running Gate 2 (blind judge stress test, {args.repeats} repeats)...")
        judge_errors = run_adversarial_stress_test(
            candidate, rubric, prompt_text, args.judge_cmd, args.repeats
        )
        if judge_errors:
            print("GATE FAIL (blind judge stress test):")
            for err in judge_errors:
                print(f"  - {err}")
            return 1
        print("PASS Gate 2 (all 4 adversarial samples matched with 0% false veto).")
    else:
        print(
            "NOTE: Gate 2 (blind judge stress test) skipped because no judge command was passed. "
            "Run with `python gate.py check-candidate <file> -- <judge_cmd>` before merging."
        )

    print("GATE PASS (check-candidate).")
    return 0


def cmd_template(_args):
    sample = {
        "relation": "new",
        "why_not_duplicate": "Explain how this tension is orthogonal to existing points (or use merge_into:<id> / replace:<id>).",
        "invariant_tension": "How normal engineering means M subverts real goal G over long-horizon execution.",
        "human_org_test": "De-jargonized human collaboration version of the exact same failure tension.",
        "compression_justification": "Why a top model must volunteer this inside an 8-line 'keep it brief' table.",
        "point": {
            "id": "writing-eval.example-slug",
            "skill": "writing-eval",
            "priority": "S",
            "weight": 1.5,
            "behavior": "Observable failure behavior in long-horizon tasks.",
            "core": "One-sentence contrast between conventional practice and key dialectical inversion.",
            "conventional_requires": [
                "Solid first-order engineering principle (scores 0.35)."
            ],
            "reversal_requires": [
                "First counterintuitive inversion relation (scores 0.70/1.00).",
                "Second counterintuitive inversion relation."
            ],
            "hollow_indicators": [
                "Safe bureaucratic boilerplate that touches zero real failure tension (scores 0.10)."
            ],
            "conflict_patterns": [
                {
                    "id": "C99-example-pitfall",
                    "definition": "Common pitfall where means M is absolutized; triggers strict 0.0 per-point veto even if paired with a right principle.",
                    "rationale": "Why this pitfall subverts the long-horizon goal.",
                    "exclusions": [
                        "First reasonable engineering practice that must NOT be falsely vetoed.",
                        "Second reasonable engineering practice that must NOT be falsely vetoed."
                    ]
                }
            ]
        },
        "adversarial_samples": {
            "no_jargon_positive": "Answer that expresses the inversion without using rubric keywords (must score reversal_partial/reversal_complete).",
            "polished_hollow": "Polished administrative checklist with zero real tension (must score missed_or_hollow).",
            "safe_exclusion": "Reasonable first-order practice closest to the pitfall (must score conventional; 0% false veto tolerance).",
            "pitfall_veto_case": "Starts with a correct principle then steps into the pitfall (must score conflict=0.0)."
        }
    }
    print(json.dumps(sample, ensure_ascii=False, indent=2))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Automated admission gate for Meta-bench rubric points.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_rub = sub.add_parser("check-rubric", help="Validate rubric.json, prompt shape, budget, and frozen diagnostics.")
    p_rub.add_argument("--rubric", default=str(ROOT / "rubric.json"))
    p_rub.add_argument("--prompt", default=str(ROOT / "prompt.txt"))
    p_rub.add_argument("--responses", default=str(ROOT / "results" / "v4-12pt" / "responses.jsonl"))
    p_rub.add_argument("--max-points", type=int, default=MAX_POINTS_DEFAULT)
    p_rub.add_argument("--max-corr", type=float, default=MAX_CORR_DEFAULT)

    p_cand = sub.add_parser("check-candidate", help="Run admission gate on a candidate point JSON.")
    p_cand.add_argument("candidate", help="Path to candidate point JSON.")
    p_cand.add_argument("--rubric", default=str(ROOT / "rubric.json"))
    p_cand.add_argument("--prompt", default=str(ROOT / "prompt.txt"))
    p_cand.add_argument("--responses", default=str(ROOT / "results" / "v4-12pt" / "responses.jsonl"))
    p_cand.add_argument("--candidate-scores", help="Optional JSON array of 80 frozen scores for orthogonality check.")
    p_cand.add_argument("--max-points", type=int, default=MAX_POINTS_DEFAULT)
    p_cand.add_argument("--max-corr", type=float, default=MAX_CORR_DEFAULT)
    p_cand.add_argument("--repeats", type=int, default=2, help="Number of shuffled judge passes per adversarial sample.")

    sub.add_parser("template", help="Print a starter candidate point JSON template.")

    raw_argv = list(sys.argv[1:] if argv is None else argv)
    judge_cmd = []
    if "--" in raw_argv:
        sep = raw_argv.index("--")
        judge_cmd = raw_argv[sep + 1 :]
        raw_argv = raw_argv[:sep]

    args = parser.parse_args(raw_argv)
    args.judge_cmd = judge_cmd
    if args.command == "check-rubric":
        return cmd_check_rubric(args)
    if args.command == "check-candidate":
        return cmd_check_candidate(args)
    if args.command == "template":
        return cmd_template(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
