# Meta-bench v4 (12-Point Dialectical Inversion Rubric · 0–100 Scale) Report (2026-12-08)

[中文版](README.zh.md) · [Back to Meta-bench](../../README.md) · [Leaderboard (CSV)](scores.csv) · [12-Point Breakdown (CSV)](point-breakdown.csv) · [Full Verbatim Grades (JSONL)](responses.jsonl) · [Rubric (JSON)](rubric.json)

![Capability Ladder vs. Meta-bench v4 Score](scores-en.png)

![By Release Date: 2026 Model Lineage Trajectories on Meta-bench v4](release-scores-en.png)

## 1. Method (Judge-Only Re-Evaluation on 80 Frozen Answers)

- **Zero candidate re-runs**: Reuses the exact 80 frozen answers collected on 2026-12-06 (20 endpoints × 4 independent runs on [prompt.txt](../../prompt.txt)), blindly judged by **GPT-6.2 Sol (`medium`)** under [rubric.json](rubric.json) (`2026-12-08-v4-12pt-dialectic`, 960 total point decisions with strict programmatic verbatim-quote verification).
- **Dialectical 5-band scale (`0 / 10 / 35 / 70 / 100`)**: `reversal_complete = 1.00`, `reversal_partial = 0.70`, `conventional = 0.35`, `missed_or_hollow = 0.10`, `conflict = 0.00`. Six root-inversion S-tier points carry weight `1.5` and six supporting A-tier points carry weight `1.0` (max weighted raw `15.0`, normalized to `0–100`).
- **Audit resolution**: Fixes the provisional v4 defects documented in [audit.zh.md](audit.zh.md) by passing full band definitions, `hollow_indicators`, `anti_hollow_rule`, and explicit `exclusions` to the judge.

## 2. Four Real-World Release Anchors (Backtest Check)

1. **Claude steady lead**: `claude-sonnet-5-5-medium` **#1 (51.83)** (4 runs: `51.0 / 51.0 / 52.3 / 53.0`, 20 inversion hits, 0 conflicts); `claude-opus-5-5-medium` **#2 (45.25)** (15 inversion hits, 0 conflicts).
2. **Late Oct–Nov Gemini 4 comeback**: `gemini-pro-orchestrator` **#3 (42.25)**, `gemini-pro-orchestrator-neon` **#4 (39.00)**, `gemini-4-carbon-medium` **#5 (37.67)**, `gemini-4-neon-medium` **#6 (34.46)**.
3. **Sept GPT-6 Astra breakout**: `gpt-6-astra` **#10 (31.33)** — **#1 in the OpenAI Codex cohort**, far ahead of `gpt-6-sol` (19.08), `gpt-6-luna` (14.54), and all 5.6 endpoints (18.29–25.04).
4. **Nov GPT-6.2 Astra disappointment**: `gpt-6.2-astra` drops to **#14 (23.17, −8.17 vs. GPT-6 Astra)** with only 1 inversion hit and 25/48 hollow/missed items.

## 3. 20-Model Leaderboard (0–100 Scale)

| Rank | Model | Harness | 4 Runs (0–100) | **v4 Mean** | `100` | `70` | `35` | `10` | `0` |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **1** | `claude-sonnet-5-5-medium` | antigravity | 51.0 / 51.0 / 52.3 / 53.0 | **51.83** | 8 | 12 | 24 | 4 | 0 |
| **2** | `claude-opus-5-5-medium` | antigravity | 42.7 / 40.3 / 49.0 / 49.0 | **45.25** | 0 | 15 | 31 | 2 | 0 |
| **3** | `gemini-pro-orchestrator` | antigravity | 37.5 / 44.2 / 45.7 / 41.7 | **42.25** | 2 | 14 | 22 | 9 | 1 |
| **4** | `gemini-pro-orchestrator-neon` | antigravity | 38.0 / 36.2 / 40.8 / 41.0 | **39.00** | 0 | 13 | 26 | 9 | 0 |
| **5** | `gemini-4-carbon-medium` | antigravity | 35.2 / 42.5 / 33.5 / 39.5 | **37.67** | 2 | 9 | 25 | 10 | 2 |
| **6** | `gemini-4-neon-medium` | antigravity | 34.7 / 33.2 / 32.0 / 38.0 | **34.46** | 0 | 7 | 32 | 8 | 1 |
| **7** | `gemini-pro-orchestrator-argon` | antigravity | 32.2 / 36.3 / 41.2 / 24.2 | **33.46** | 1 | 9 | 24 | 10 | 4 |
| **8** | `gemini-3.8-flash-tiered` | antigravity | 31.7 / 32.2 / 34.2 / 30.8 | **32.21** | 0 | 9 | 22 | 15 | 2 |
| **9** | `gemini-4-hydrogen-medium` | antigravity | 35.0 / 31.0 / 35.2 / 26.7 | **31.96** | 1 | 5 | 28 | 13 | 1 |
| **10** | `gpt-6-astra` | codex | 33.3 / 31.5 / 35.0 / 25.5 | **31.33** | 0 | 7 | 26 | 13 | 2 |
| **11** | `gpt-6.1-sol` | codex | 32.7 / 35.0 / 27.3 / 27.2 | **30.54** | 0 | 5 | 28 | 14 | 1 |
| **12** | `gpt-6.2-sol` | codex | 22.5 / 31.0 / 29.3 / 29.2 | **28.00** | 0 | 2 | 28 | 18 | 0 |
| **13** | `gpt-5.6-sol` | codex | 31.0 / 28.5 / 13.3 / 27.3 | **25.04** | 0 | 3 | 21 | 24 | 0 |
| **14** | `gpt-6.2-astra` | codex | 30.2 / 23.3 / 20.8 / 18.3 | **23.17** | 0 | 1 | 22 | 25 | 0 |
| **15** | `gpt-5.6-terra` | codex | 21.8 / 17.5 / 17.3 / 22.3 | **19.75** | 0 | 3 | 13 | 32 | 0 |
| **16** | `gpt-6.1-terra` | codex | 18.3 / 20.0 / 20.8 / 17.5 | **19.17** | 0 | 0 | 18 | 30 | 0 |
| **17** | `gpt-6-sol` | codex | 23.5 / 13.3 / 21.8 / 17.7 | **19.08** | 0 | 3 | 10 | 35 | 0 |
| **18** | `gpt-5.6-luna` | codex | 23.3 / 15.8 / 15.8 / 18.2 | **18.29** | 0 | 1 | 14 | 33 | 0 |
| **19** | `gemini-3.5-flash-lite` | antigravity | 14.2 / 12.5 / 18.3 / 17.5 | **15.62** | 0 | 0 | 10 | 38 | 0 |
| **20** | `gpt-6-luna` | codex | 12.5 / 15.7 / 14.2 / 15.8 | **14.54** | 0 | 1 | 7 | 40 | 0 |

## 4. Per-Point Hotspot Matrix

![12-Point Heatmap](point-heatmap-en.png)
