from pathlib import Path
import json,statistics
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
lines=["# MetaBench v4 十二点评测报告","",f"冻结答卷 {len(answers)} 份，来自 20 个端点，每端点 4 轮。已完成新判定 {len(graded)}/80 份，共 {12*len(graded)}/960 项。","",
"评分原则："+rubric["principle"],"",
"档位为 0 / 10 / 35 / 70 / 100。明确冲突为 0，未涉及或空话为 10。六个技能各占六分之一，技能内按 S 级 1.5、A 级 1.0 加权。裁判为 GPT-6.2 Sol（medium）。",""]
if len(graded)==80:
    assert len(groups)==20 and all(len(v)==4 for v in groups.values())
    lines+=["|模型|入口|四轮得分|均分|","|---|---|---|---:|"]
    for (model,harness),values in sorted(groups.items(),key=lambda item:-statistics.mean(item[1])):
        lines.append(f"|{model}|{harness}|"+", ".join(f"{v:.2f}" for v in values)+f"|{statistics.mean(values):.2f}|")
else:
    lines+=["## 执行状态","","尚无完整排名。2026-12-08 的联网重评请求被自动审批拒绝，原因是向 GPT-6.2 Sol 服务发送既有答卷需明确的数据传输授权。校准与预测检验待执行。"]
lines+=["","[评分细则](rubric.json) · [运行入口](run.py) · [冻结输入](../v3-verified-2026-12-08/candidate-answers.jsonl)"]
(here/"README.zh.md").write_text("\n".join(lines)+"\n","utf8")
