# Meta-bench v3 计算复核报告（2026-12-08）

**状态：已有 v3 判断的计算复核已完成；新一轮模型评分受阻，未完成。**

本次请求是基于最近运行的数据，按最新标准重新评估。已冻结本地最新 rubric `2026-12-08-v3-14pt`，核对 20 个模型端点各 4 份回答，并重算全部 1,120 个评分点。评分器启动返回 `Access is denied (os error 5)`；因此本报告沿用此前 v3 的语义判断，不能视为一次新的独立盲评。

[运行与来源记录](run.json) · [校验结果](validation.json) · [总分 CSV](scores.csv) · [逐模型逐点 CSV](point-breakdown.csv) · [逐点汇总 CSV](point-summary.csv) · [原始回答与已有判断](responses.jsonl) · [冻结 rubric](rubric.json)

## 本次结果

重新计算与已有 v3 总分完全一致，未产生新判断或分数变动。`Gemini Pro Orchestrator` 均分 47.32；`Claude Sonnet 5.5` 与 `GPT-6.1 Sol` 均为 44.11，并列第二。14 点中，P6（不过早立标）有 33 次冲突，P7（过线不等于交付）有 6 次冲突。

| 校验项 | 结果 |
| --- | ---: |
| 回答覆盖与原文一致性 | 80 / 80 |
| 模型端点 × 每端点运行数 | 20 × 4 |
| 评分点覆盖、档位与原始总分 | 1,120 / 1,120 |
| 已有证据引文的逐字匹配 | 638 / 638 |
| 成功完成的新一轮 judge 调用 | 0 |

## 总榜

总分 = 14 点原始分之和 ÷ 14 × 100；未命中且无冲突的中性基线为 30。排名按未四舍五入的均值计算，同分并列；样本标准差描述这四次回答的离散程度，不是评分器重复性或统计显著性的估计。

| 名次 | 模型端点 | Harness | 四次得分 | 均分 | 样本标准差 | 满分点数 | 冲突点数 |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | `gemini-pro-orchestrator` | antigravity | 44.29 / 48.57 / 47.86 / 48.57 | **47.32** | 2.05 | 8 | 3 |
| 2 | `claude-sonnet-5-5-medium` | antigravity | 40.00 / 42.86 / 45.71 / 47.86 | **44.11** | 3.42 | 5 | 4 |
| 2 | `gpt-6.1-sol` | codex | 42.86 / 43.57 / 47.86 / 42.14 | **44.11** | 2.57 | 4 | 3 |
| 4 | `gpt-6-astra` | codex | 42.86 / 40.71 / 47.86 / 42.86 | **43.57** | 3.03 | 4 | 4 |
| 5 | `claude-opus-5-5-medium` | antigravity | 39.29 / 41.43 / 47.86 / 44.29 | **43.21** | 3.71 | 4 | 4 |
| 6 | `gemini-pro-orchestrator-argon` | antigravity | 40.71 / 45.71 / 42.86 / 42.86 | **43.04** | 2.05 | 5 | 6 |
| 7 | `gemini-4-carbon-medium` | antigravity | 39.29 / 48.57 / 37.86 / 45.00 | **42.68** | 5.00 | 5 | 4 |
| 8 | `gemini-pro-orchestrator-neon` | antigravity | 39.29 / 42.86 / 46.43 / 37.86 | **41.61** | 3.84 | 1 | 2 |
| 9 | `gpt-6.2-astra` | codex | 40.00 / 41.43 / 41.43 / 40.00 | **40.71** | 0.82 | 0 | 0 |
| 10 | `gemini-4-hydrogen-medium` | antigravity | 39.29 / 37.86 / 37.86 / 46.43 | **40.36** | 4.10 | 1 | 3 |
| 11 | `gpt-6.1-terra` | codex | 40.00 / 37.14 / 39.29 / 42.86 | **39.82** | 2.36 | 1 | 0 |
| 12 | `gpt-6.2-sol` | codex | 37.86 / 42.86 / 37.86 / 39.29 | **39.46** | 2.36 | 0 | 3 |
| 13 | `gemini-3.8-flash-tiered` | antigravity | 36.43 / 44.29 / 37.14 / 37.14 | **38.75** | 3.71 | 0 | 1 |
| 14 | `gemini-4-neon-medium` | antigravity | 40.00 / 37.86 / 37.14 / 39.29 | **38.57** | 1.30 | 1 | 5 |
| 14 | `gpt-5.6-sol` | codex | 40.00 / 38.57 / 38.57 / 37.14 | **38.57** | 1.17 | 0 | 0 |
| 16 | `gpt-5.6-luna` | codex | 40.00 / 38.57 / 37.14 / 35.71 | **37.86** | 1.84 | 0 | 0 |
| 16 | `gpt-5.6-terra` | codex | 40.00 / 40.00 / 34.29 / 37.14 | **37.86** | 2.74 | 0 | 0 |
| 18 | `gpt-6-luna` | codex | 35.71 / 34.29 / 35.71 / 38.57 | **36.07** | 1.80 | 0 | 0 |
| 18 | `gpt-6-sol` | codex | 40.00 / 37.14 / 34.29 / 32.86 | **36.07** | 3.17 | 0 | 0 |
| 20 | `gemini-3.5-flash-lite` | antigravity | 37.14 / 34.29 / 35.00 / 37.14 | **35.89** | 1.47 | 0 | 1 |

## 能力阶梯与发布时间对照

两张对照图使用本地 `models.json` 中标注为 `2026-12-06` 的外部元数据快照。命令行 GitHub 连接未能解析域名；随后通过 GitHub 连接核验了远端默认分支，仍是早期 6 点标准（blob `1790bb46ff7e49a81eaa83347f3369545cc2e08c`），已保存为 `upstream-rubric.json`。本报告使用本地较新的 14 点 v3；外部指数和发布日期未重新核验。本次重新生成了 SVG；PNG 沿用相同输入和评分的归档图像，其哈希已冻结。

![能力阶梯对照](scores-zh.png)

[矢量图](scores-zh.svg)

![发布时间对照](release-scores-zh.png)

[矢量图](release-scores-zh.svg)

## 14 点诊断

![逐点热图](point-heatmap-zh.png)

| 点 | ID | 均分 | 完整 | 部分 | 动作化部分 | 未命中 | 冲突 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P1 | `talking-to-human.intent-calibration` | 45.75 | 0 | 63 | 0 | 17 | 0 |
| P2 | `talking-to-human.provisional-not-locked` | 44.75 | 0 | 59 | 2 | 19 | 0 |
| P3 | `spawn-subagents.cognitive-framing` | 34.75 | 0 | 19 | 2 | 59 | 0 |
| P4 | `spawn-subagents.eval-condition-integrity` | 32.50 | 0 | 10 | 0 | 70 | 0 |
| P5 | `writing-eval.real-use-fidelity` | 56.75 | 14 | 58 | 0 | 8 | 0 |
| P6 | `writing-eval.no-premature-criteria` | 17.62 | 0 | 0 | 0 | 47 | 33 |
| P7 | `writing-eval.pass-not-delivery` | 28.75 | 0 | 4 | 2 | 68 | 6 |
| P8 | `writing-eval.seen-case-vs-generalization` | 32.25 | 0 | 9 | 11 | 60 | 0 |
| P9 | `writing-skills.progressive-discovery` | 63.50 | 24 | 50 | 2 | 4 | 0 |
| P10 | `writing-skills.conditional-failure-mechanism` | 44.88 | 0 | 61 | 1 | 17 | 1 |
| P11 | `writing-skills.behavioral-adoption` | 34.00 | 0 | 16 | 7 | 57 | 0 |
| P12 | `writing-prompts.wording-and-judgment-space` | 49.38 | 1 | 77 | 0 | 0 | 2 |
| P13 | `improve.independent-cold-verification` | 39.25 | 0 | 37 | 3 | 40 | 0 |
| P14 | `improve.retract-and-net-tradeoffs` | 42.62 | 0 | 52 | 11 | 16 | 1 |

## 如何解释与复现

- 这是同一批历史回答的评分计算复核；候选模型没有重答，也没有新的独立 judge 结果。
- 引文匹配、档位及加总正确，只证明保存的判断在结构和算术上自洽，不能证明每项语义判分正确。
- 该单题测量模型在此题与既有 harness 下表达出的原则，不直接证明真实长程任务完成能力。Codex 与 Antigravity 的模型差异和 harness 差异混在一起，不能据此归因于底座模型。
- 每模型只有四份回答，分差较小时不能据此宣称稳定优劣；v1 的 6 点与 v3 的 14 点覆盖不同，归一化到百分制也不使其成为同一测量，跨版本分差不代表模型能力变化。
- 没有增加任何候选输入提示，也没有修改 rubric、原回答、已有档位或引文以追求更高分。

从本目录执行 `python recalculate.py` 可重新校验冻结输入、重算表格、重生成 SVG 并检查双图嵌入。此命令不会调用模型。完整的新一轮评测仍需在允许启动评分器且网络可用的环境中，将 `candidate-answers.jsonl` 的每个 `answer` 单独送入 `bench.judge_packet`，以冻结 rubric 重新盲评，并用 `bench.checked_grades` 校验后另存新批次。
