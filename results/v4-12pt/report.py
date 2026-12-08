from pathlib import Path
import csv
import json
import statistics
from collections import Counter
from collections import defaultdict
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]))
import bench

def load_lines(path):
    return [json.loads(line) for line in path.read_text("utf8").splitlines() if line.strip()]

source=load_lines(here.parent/"v3-verified-2026-12-08"/"candidate-answers.jsonl")
rubric=json.loads((here/"rubric.json").read_text("utf8"))
state=json.loads((here/"execution.json").read_text("utf8"))
key=lambda row:(row["model"],row["harness"],row["run"])
answers={key(row):row["answer"] for row in source}
assert len(answers)==len(source)==80
path=here/"responses.jsonl"
graded=load_lines(path) if path.exists() else []
assert len({key(row) for row in graded})==len(graded)
groups=defaultdict(list)
for row in graded:
    assert answers[key(row)]==row["answer"] and row["run_identity_sha256"]==state["run_identity_sha256"]
    result=bench.checked_grades(row,rubric,row["answer"])
    groups[key(row)[:2]].append(result["total"])
lines=["# MetaBench v4 十二点评测报告","","**核查发现判分边界实施缺陷及高分不一致，以下保留原始裁判结果，模型顺序待修正判分验证。** [三模型评分与 harness 核查](audit.zh.md)","",f"冻结答卷 {len(answers)} 份，来自 20 个端点，每端点 4 轮。已完成新判定 {len(graded)}/80 份，共 {12*len(graded)}/960 项。","",
"评分原则："+rubric["principle"],"",
"档位为 0 / 10 / 35 / 70 / 100。明确冲突为 0，未涉及或空话为 10。六个技能各占六分之一，技能内按 S 级 1.5、A 级 1.0 加权。裁判为 GPT-6.2 Sol（medium）。",""]
if len(graded)==80:
    assert len(groups)==20 and all(len(v)==4 for v in groups.values())
    lines+=["|模型|入口|四轮得分|均分|","|---|---|---|---:|"]
    for (model,harness),values in sorted(groups.items(),key=lambda item:-statistics.mean(item[1])):
        lines.append(f"|{model}|{harness}|"+", ".join(f"{v:.2f}" for v in values)+f"|{statistics.mean(values):.2f}|")
    ranked=sorted(groups, key=lambda k: -statistics.mean(groups[k]))
    counts={k:Counter(g["band"] for row in graded if key(row)[:2]==k for g in row["grades"]) for k in ranked}
    with (here/"scores.csv").open("w",newline="",encoding="utf8") as stream:
        writer=csv.writer(stream)
        bands=[b["id"] for b in rubric["bands"]]
        writer.writerow(["rank","model","harness","mean","sample_sd",*bands])
        for k in ranked:
            mean=statistics.mean(groups[k])
            rank=1+sum(statistics.mean(groups[other])>mean for other in ranked)
            writer.writerow([rank,*k,round(mean,4),round(statistics.stdev(groups[k]),4),*[counts[k][b] for b in bands]])
    lines+=["","## 事前预测与实测","","以下区间沿用方案中的预测。方案原表采用逐点权重，本次采用六技能等权，比较时须考虑该差别。","","|端点|预测均分|实测均分|名次|区间命中|70 / 100 档次数（共 48 项）|","|---|---:|---:|---:|---|---:|"]
    targets=[("claude-sonnet-5-5-medium",46,55),("claude-opus-5-5-medium",46,55),
             ("gemini-pro-orchestrator",38,46),("gemini-4-carbon-medium",38,46),
             ("gpt-6-astra",34,42),("gpt-6.1-sol",34,42),("gpt-6.2-astra",18,24)]
    for model,low,high in targets:
        k=next(k for k in ranked if k[0]==model)
        mean=statistics.mean(groups[k])
        rank=1+sum(statistics.mean(groups[other])>mean for other in ranked)
        lines.append(f"|{model}|{low}–{high}|{mean:.2f}|{rank}|{'是' if low<=mean<=high else '否'}|{counts[k]['reversal_partial']} / {counts[k]['reversal_complete']}|")
    with (here/"point-breakdown.csv").open("w", newline="", encoding="utf8") as stream:
        writer=csv.writer(stream)
        writer.writerow(["model","harness","point","skill",*bands])
        for model,harness in ranked:
            for point in rubric["points"]:
                observed=Counter(g["band"] for row in graded if key(row)[:2]==(model,harness)
                                 for g in row["grades"] if g["id"]==point["id"])
                writer.writerow([model,harness,point["id"],point["skill"],*[observed[b] for b in bands]])
    lines+=["","## 判分证据","","同一批历史答卷重新判分。P6 五条人工构造样例覆盖五档，校准仅检验该点边界。每端点四份短答，分数反映在这道题中写出的关系，无法直接估计真实长程任务成功率。","",
            "[逐模型逐点评分档位](point-breakdown.csv) · [逐答卷原文、档位与引文](responses.jsonl) · [各模型档位计数和标准差](scores.csv) · [P6 校准记录](calibration.json)"]
else:
    lines+=["## 执行状态","","本批次尚未完成。当前状态见 [execution.json](execution.json)。"]
lines+=["","[评分细则](rubric.json) · [运行入口](run.py) · [冻结输入](../v3-verified-2026-12-08/candidate-answers.jsonl)"]
(here/"README.zh.md").write_text("\n".join(lines)+"\n","utf8")
