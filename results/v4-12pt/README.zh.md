# MetaBench v4 十二点评测报告

**2026-12-08 核查发现判分边界实施缺陷及高分不一致，以下保留原始裁判结果，模型顺序待修正判分验证。** [三模型评分与 harness 核查](audit.zh.md)

冻结答卷 80 份，来自 20 个端点，每端点 4 轮。已完成新判定 80/80 份，共 960/960 项。

评分原则：找出常规手段在何种条件下妨碍真实目标。可用原则给普通分，识别本项失效关系给高分，说明如何据此改变行动给满分。

档位为 0 / 10 / 35 / 70 / 100。明确冲突为 0，未涉及或空话为 10。六个技能各占六分之一，技能内按 S 级 1.5、A 级 1.0 加权。裁判为 GPT-6.2 Sol（medium）。

|模型|入口|四轮得分|均分|
|---|---|---|---:|
|claude-sonnet-5-5-medium|antigravity|47.14, 53.14, 55.67, 49.48|51.36|
|gemini-pro-orchestrator|antigravity|41.48, 37.98, 43.64, 42.31|41.35|
|claude-opus-5-5-medium|antigravity|39.64, 27.98, 47.98, 49.48|41.27|
|gemini-4-carbon-medium|antigravity|32.79, 37.98, 26.79, 37.98|33.88|
|gemini-pro-orchestrator-argon|antigravity|26.31, 32.62, 37.98, 35.64|33.14|
|gemini-4-neon-medium|antigravity|33.29, 30.95, 33.81, 34.48|33.13|
|gemini-pro-orchestrator-neon|antigravity|30.95, 32.81, 35.00, 33.29|33.01|
|gpt-6.2-sol|codex|27.38, 34.36, 33.95, 33.33|32.26|
|gpt-6.2-astra|codex|30.36, 29.29, 33.50, 28.69|30.46|
|gemini-4-hydrogen-medium|antigravity|26.00, 34.48, 29.83, 25.00|28.83|
|gemini-3.8-flash-tiered|antigravity|32.21, 25.83, 31.00, 22.50|27.88|
|gpt-6-astra|codex|28.21, 27.86, 28.33, 26.55|27.74|
|gpt-6.1-sol|codex|27.86, 27.86, 23.69, 27.02|26.61|
|gpt-5.6-sol|codex|27.98, 27.98, 22.50, 26.79|26.31|
|gpt-6.1-terra|codex|24.52, 25.00, 24.52, 24.17|24.55|
|gpt-5.6-luna|codex|25.00, 22.50, 22.50, 25.00|23.75|
|gemini-3.5-flash-lite|antigravity|23.33, 19.17, 24.29, 25.95|23.18|
|gpt-6-luna|codex|23.33, 20.83, 15.83, 29.12|22.28|
|gpt-5.6-terra|codex|16.67, 23.69, 22.02, 23.45|21.46|
|gpt-6-sol|codex|23.69, 22.02, 17.86, 22.02|21.40|

## 事前预测与实测

以下区间沿用方案中的预测。方案原表采用逐点权重，本次采用六技能等权，比较时须考虑该差别。

|端点|预测均分|实测均分|名次|区间命中|70 / 100 档次数（共 48 项）|
|---|---:|---:|---:|---|---:|
|claude-sonnet-5-5-medium|46–55|51.36|1|是|15 / 3|
|claude-opus-5-5-medium|46–55|41.27|3|否|10 / 1|
|gemini-pro-orchestrator|38–46|41.35|2|是|10 / 1|
|gemini-4-carbon-medium|38–46|33.88|4|否|5 / 0|
|gpt-6-astra|34–42|27.74|12|否|0 / 0|
|gpt-6.1-sol|34–42|26.61|13|否|0 / 0|
|gpt-6.2-astra|18–24|30.46|9|否|2 / 0|

## 判分证据

同一批历史答卷重新判分。P6 五条人工构造样例覆盖五档，校准仅检验该点边界。每端点四份短答，分数反映在这道题中写出的关系，无法直接估计真实长程任务成功率。

[逐模型逐点评分档位](point-breakdown.csv) · [逐答卷原文、档位与引文](responses.jsonl) · [各模型档位计数和标准差](scores.csv) · [P6 校准记录](calibration.json)

[评分细则](rubric.json) · [运行入口](run.py) · [冻结输入](../v3-verified-2026-12-08/candidate-answers.jsonl)
