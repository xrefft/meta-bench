#!/usr/bin/env python3
"""Recalculate this frozen report; this command never calls a model judge."""

from collections import Counter, defaultdict
import csv
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import statistics
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
import bench
import charts


def read_json(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def read_jsonl(name):
    return [json.loads(line) for line in (HERE / name).read_text(encoding="utf-8").splitlines() if line.strip()]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def table_csv(name, fields, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def key(row):
    return row["harness"], row["model"], row["run"]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    manifest = read_json("run.json")
    for name, expected in manifest["frozen_sha256"].items():
        if sha(HERE / name) != expected:
            raise ValueError(f"frozen input changed: {name}")
    for name, expected in manifest["implementation_sha256"].items():
        if sha(ROOT / name) != expected:
            raise ValueError(f"implementation changed: {name}; use the recorded repository commit")

    rubric = read_json("rubric.json")
    registry = read_json("models.json")["models"]
    point_ids = [point["id"] for point in rubric["points"]]
    bands = {band["id"]: Decimal(str(band["score"])) for band in rubric["bands"]}
    maximum = max(bands.values()) * len(point_ids)
    responses = read_jsonl("responses.jsonl")
    candidates = read_jsonl("candidate-answers.jsonl")
    candidate_map = {key(row): row for row in candidates}
    assert len(candidate_map) == len(candidates) == 80, "duplicate or missing source answers"
    assert len({key(row) for row in responses}) == len(responses) == 80, "duplicate or missing judgments"
    assert set(candidate_map) == {key(row) for row in responses}, "response coverage differs from inputs"

    by_model = defaultdict(list)
    evidence_count = 0
    for row in responses:
        candidate = candidate_map[key(row)]
        assert candidate["answer"] == row["answer"], f"answer changed: {key(row)}"
        assert candidate["v1_total"] == row["v1_total"], f"historical score changed: {key(row)}"
        checked = bench.checked_grades(row, rubric, row["answer"])
        assert checked["total"] == row["total"] and checked["max_score"] == row["max_score"]
        assert [grade["id"] for grade in row["grades"]] == point_ids
        for grade in row["grades"]:
            assert Decimal(str(grade["score"])) == bands[grade["band"]], "stored score disagrees with band"
            evidence_count += bool(grade["evidence"].strip())
        by_model[(row["harness"], row["model"])].append(row)
    assert len(by_model) == 20

    summaries = []
    for (harness, model), rows in by_model.items():
        rows.sort(key=lambda row: row["run"])
        assert [row["run"] for row in rows] == [1, 2, 3, 4], model
        raw_totals = [sum(bands[g["band"]] for g in row["grades"]) for row in rows]
        scores = [total / maximum * 100 for total in raw_totals]
        counts = Counter(g["band"] for row in rows for g in row["grades"])
        summaries.append(dict(harness=harness, model=model, mean=sum(raw_totals) / 4 / maximum * 100,
                              scores=scores, stdev=statistics.stdev(map(float, scores)),
                              counts=counts, rows=rows))
    summaries.sort(key=lambda row: (-row["mean"], row["model"]))
    score_rows, point_rows = [], []
    for row in summaries:
        row["rank"] = 1 + sum(other["mean"] > row["mean"] for other in summaries)
        score_rows.append(dict(rank=row["rank"], harness=row["harness"], model=row["model"], n=4,
                               **{f"run{i+1}_100": f"{score:.6f}" for i, score in enumerate(row["scores"])},
                               mean_100=f"{row['mean']:.6f}", sample_sd_100=f"{row['stdev']:.6f}",
                               min_100=f"{min(row['scores']):.6f}", max_100=f"{max(row['scores']):.6f}",
                               complete=row["counts"]["complete"], conflict=row["counts"]["conflict"]))
        for point in rubric["points"]:
            grades = [next(g for g in run["grades"] if g["id"] == point["id"]) for run in row["rows"]]
            counts = Counter(g["band"] for g in grades)
            point_rows.append(dict(model=row["model"], harness=row["harness"], point_id=point["id"],
                                   mean_100=f"{sum(bands[g['band']] for g in grades) / 4 * 100:.6f}",
                                   **{band: counts[band] for band in bands}))
    table_csv("scores.csv", list(score_rows[0]), score_rows)
    table_csv("point-breakdown.csv", list(point_rows[0]), point_rows)
    point_summary = []
    for i, point in enumerate(rubric["points"], 1):
        grades = [g for row in responses for g in row["grades"] if g["id"] == point["id"]]
        counts = Counter(g["band"] for g in grades)
        point_summary.append(dict(point=f"P{i}", point_id=point["id"],
                                  mean_100=f"{sum(bands[g['band']] for g in grades) / 80 * 100:.6f}",
                                  **{band: counts[band] for band in bands}))
    table_csv("point-summary.csv", list(point_summary[0]), point_summary)

    # Regenerate the vector charts; the unchanged archived PNG renders are retained.
    ids, chart_summary = charts.summarize_responses([HERE / "responses.jsonl"], rubric, registry)
    for lang in ("en", "zh"):
        for stem, svg in (("scores", charts.render_aa_ladder_svg(chart_summary, registry, lang)),
                          ("release-scores", charts.render_release_timeline_svg(chart_summary, registry, lang)),
                          ("point-heatmap", charts.render_point_heatmap_svg(ids, chart_summary, registry, lang))):
            (HERE / f"{stem}-{lang}.svg").write_text(svg, encoding="utf-8")

    overall = Counter(g["band"] for row in responses for g in row["grades"])
    audit = dict(status="passed", rubric_version=rubric["version"], candidates=80, models=20,
                 runs_per_model=4, point_grades=80 * len(point_ids), verbatim_quotes_checked=evidence_count,
                 band_counts=dict(overall), answer_mismatches=0, total_mismatches=0,
                 score_changes_from_saved_v3=0, fresh_judge_calls_succeeded=0,
                 semantic_rejudging_performed=False,
                 limits="Structural and arithmetic verification cannot establish semantic correctness of saved judgments.")
    write_json("validation.json", audit)

    lines = [
        "# Meta-bench v3 计算复核报告（2026-12-08）", "",
        "**状态：已有 v3 判断的计算复核已完成；新一轮模型评分受阻，未完成。**", "",
        "本次请求是基于最近运行的数据，按最新标准重新评估。已冻结本地最新 rubric `2026-12-08-v3-14pt`，"
        "核对 20 个模型端点各 4 份回答，并重算全部 1,120 个评分点。评分器启动返回 `Access is denied (os error 5)`；"
        "因此本报告沿用此前 v3 的语义判断，不能视为一次新的独立盲评。", "",
        "[运行与来源记录](run.json) · [校验结果](validation.json) · [总分 CSV](scores.csv) · "
        "[逐模型逐点 CSV](point-breakdown.csv) · [逐点汇总 CSV](point-summary.csv) · "
        "[原始回答与已有判断](responses.jsonl) · [冻结 rubric](rubric.json)", "",
        "## 本次结果", "",
        "重新计算与已有 v3 总分完全一致，未产生新判断或分数变动。`Gemini Pro Orchestrator` 均分 47.32；"
        "`Claude Sonnet 5.5` 与 `GPT-6.1 Sol` 均为 44.11，并列第二。"
        "14 点中，P6（不过早立标）有 33 次冲突，P7（过线不等于交付）有 6 次冲突。", "",
        "| 校验项 | 结果 |", "| --- | ---: |",
        "| 回答覆盖与原文一致性 | 80 / 80 |",
        "| 模型端点 × 每端点运行数 | 20 × 4 |",
        "| 评分点覆盖、档位与原始总分 | 1,120 / 1,120 |",
        f"| 已有证据引文的逐字匹配 | {evidence_count} / {evidence_count} |",
        "| 成功完成的新一轮 judge 调用 | 0 |", "",
        "## 总榜", "",
        "总分 = 14 点原始分之和 ÷ 14 × 100；未命中且无冲突的中性基线为 30。"
        "排名按未四舍五入的均值计算，同分并列；样本标准差描述这四次回答的离散程度，不是评分器重复性或统计显著性的估计。", "",
        "| 名次 | 模型端点 | Harness | 四次得分 | 均分 | 样本标准差 | 满分点数 | 冲突点数 |",
        "| ---: | --- | --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for row in summaries:
        runs = " / ".join(f"{score:.2f}" for score in row["scores"])
        lines.append(f"| {row['rank']} | `{row['model']}` | {row['harness']} | {runs} | **{row['mean']:.2f}** | "
                     f"{row['stdev']:.2f} | {row['counts']['complete']} | {row['counts']['conflict']} |")
    lines += ["", "## 能力阶梯与发布时间对照", "",
              "两张对照图使用本地 `models.json` 中标注为 `2026-12-06` 的外部元数据快照。"
              "命令行 GitHub 连接未能解析域名；随后通过 GitHub 连接核验了远端默认分支，仍是早期 6 点标准"
              "（blob `1790bb46ff7e49a81eaa83347f3369545cc2e08c`），已保存为 `upstream-rubric.json`。"
              "本报告使用本地较新的 14 点 v3；外部指数和发布日期未重新核验。"
              "本次重新生成了 SVG；PNG 沿用相同输入和评分的归档图像，其哈希已冻结。", "",
              "![能力阶梯对照](scores-zh.png)", "", "[矢量图](scores-zh.svg)", "",
              "![发布时间对照](release-scores-zh.png)", "", "[矢量图](release-scores-zh.svg)", "",
              "## 14 点诊断", "", "![逐点热图](point-heatmap-zh.png)", "",
              "| 点 | ID | 均分 | 完整 | 部分 | 动作化部分 | 未命中 | 冲突 |",
              "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for row in point_summary:
        lines.append(f"| {row['point']} | `{row['point_id']}` | {float(row['mean_100']):.2f} | " +
                     " | ".join(str(row[band]) for band in bands) + " |")
    lines += ["", "## 如何解释与复现", "",
              "- 这是同一批历史回答的评分计算复核；候选模型没有重答，也没有新的独立 judge 结果。",
              "- 引文匹配、档位及加总正确，只证明保存的判断在结构和算术上自洽，不能证明每项语义判分正确。",
              "- 该单题测量模型在此题与既有 harness 下表达出的原则，不直接证明真实长程任务完成能力。"
              "Codex 与 Antigravity 的模型差异和 harness 差异混在一起，不能据此归因于底座模型。",
              "- 每模型只有四份回答，分差较小时不能据此宣称稳定优劣；v1 的 6 点与 v3 的 14 点覆盖不同，"
              "归一化到百分制也不使其成为同一测量，跨版本分差不代表模型能力变化。",
              "- 没有增加任何候选输入提示，也没有修改 rubric、原回答、已有档位或引文以追求更高分。", "",
              "从本目录执行 `python recalculate.py` 可重新校验冻结输入、重算表格、重生成 SVG 并检查双图嵌入。"
              "此命令不会调用模型。完整的新一轮评测仍需在允许启动评分器且网络可用的环境中，"
              "将 `candidate-answers.jsonl` 的每个 `answer` 单独送入 `bench.judge_packet`，以冻结 rubric 重新盲评，"
              "并用 `bench.checked_grades` 校验后另存新批次。", ""]
    (HERE / "README.zh.md").write_text("\n".join(lines), encoding="utf-8")
    english = ["# Meta-bench v3 score verification — 2026-12-08", "",
               "**Saved-judgment arithmetic verification completed; fresh model judging is blocked.**", "",
               "[中文完整报告](README.zh.md) · [Scores](scores.csv) · [Validation](validation.json) · [Provenance](run.json)", "",
               "The current local 14-point rubric was applied to 80 saved responses (20 endpoints × four runs). "
               "All 1,120 saved point grades, answer identities, totals and verbatim evidence were checked. "
               "Scores are unchanged from the previous v3 report. No fresh model judgment succeeded: "
               "the local scorer failed to initialize with Access denied. Although Git fetch failed, the GitHub connector "
               "verified that the default branch still contains the earlier six-point rubric; its content is saved as "
               "`upstream-rubric.json`. This report uses the newer local 14-point v3 rubric.", "",
               "![Capability ladder](scores-en.png)", "", "![Release timeline](release-scores-en.png)", "",
               "![Point heatmap](point-heatmap-en.png)", "",
               "The PNGs are unchanged archived renders; SVGs and CSVs were regenerated. External metadata remains "
               "the cached 2026-12-06 snapshot. Reproduce with `python recalculate.py`. This recalculates saved judgments "
               "and never calls a model. Structural correctness does not establish semantic scoring correctness or real-task validity.", ""]
    (HERE / "README.md").write_text("\n".join(english), encoding="utf-8")
    charts.verify_report_bundle(HERE, [HERE / "README.md", HERE / "README.zh.md"])
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == "__main__":
    main()
