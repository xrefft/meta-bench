# Meta-bench v4 (12-Point Dialectical Inversion · Pitfall Veto · 0–100 Scale) Report (2026-12-09)

[中文版](README.zh.md) · [Back to Meta-bench](../../README.md) · [Leaderboard (CSV)](scores.csv) · [12-Point Breakdown (CSV)](point-breakdown.csv) · [Full Verbatim Grades (JSONL)](responses.jsonl) · [Rubric (JSON)](rubric.json)

![Capability Ladder vs. Meta-bench v4 Score](scores-en.png)

![By Release Date: 2026 Model Lineage Trajectories on Meta-bench v4](release-scores-en.png)

## 1. Method (Judge-Only Re-Evaluation with Strict Per-Point Pitfall Veto)

- **Zero candidate re-runs**: Reuses the 80 frozen answers collected on 2026-12-06 (20 endpoints × 4 runs on [prompt.txt](../../prompt.txt)), blindly judged by **GPT-6.2 Sol (`medium`)** under [rubric.json](rubric.json) (`2026-12-08-v4-12pt-dialectic`, with strict per-point `pitfall_veto`: if an answer states a correct principle *and* falls into that point's common pitfall, the principle score is strictly **0**).
- **Scale**: `1.00 / 0.70 / 0.35 / 0.10 / 0.00` weighted by S-tier (`1.5`) and A-tier (`1.0`), normalized to `0–100` (`10.0` hollow baseline, `35.0` conventional line).

## 2. Four Real-World Release Anchors (Backtest Check)

1. **Claude steady lead**: `claude-sonnet-5-5-medium` **#1 (51.83)** (20 inversion hits, 0 conflicts); `claude-opus-5-5-medium` **#2 (43.62)** (14 inversion hits, 0 conflicts).
2. **Late Oct–Nov Gemini 4 comeback**: `gemini-pro-orchestrator` **#3 (41.75)**, `gemini-pro-orchestrator-neon` **#4 (39.42)**, `gemini-4-carbon-medium` **#5 (37.62)**, `gemini-4-neon-medium` **#7 (32.79)**.
3. **Sept GPT-6 Astra breakout**: `gpt-6-astra` **#6 overall (33.25)** — **#1 in the OpenAI Codex cohort**, far ahead of `gpt-6-sol` (17.58) and `gpt-6-luna` (12.71).
4. **Nov GPT-6.2 Astra disappointment**: `gpt-6.2-astra` drops to **#15 (23.00, −10.25 vs. GPT-6 Astra)** with 27/48 hollow/missed items.

## 3. 20-Model Leaderboard (0–100 Scale)

| Rank | Model | Harness | 4 Runs (0–100) | **v4 Mean** | `100` | `70` | `35` | `10` | `0` |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **1** | `claude-sonnet-5-5-medium` | antigravity | 51.0 / 51.0 / 52.3 / 53.0 | **51.83** | 8 | 12 | 24 | 4 | 0 |
| **2** | `claude-opus-5-5-medium` | antigravity | 42.7 / 36.2 / 46.7 / 49.0 | **43.62** | 0 | 14 | 30 | 4 | 0 |
| **3** | `gemini-pro-orchestrator` | antigravity | 37.5 / 42.2 / 45.7 / 41.7 | **41.75** | 1 | 15 | 22 | 9 | 1 |
| **4** | `gemini-pro-orchestrator-neon` | antigravity | 38.0 / 37.8 / 40.8 / 41.0 | **39.42** | 0 | 13 | 27 | 8 | 0 |
| **5** | `gemini-4-carbon-medium` | antigravity | 35.2 / 44.2 / 31.7 / 39.5 | **37.62** | 2 | 9 | 25 | 11 | 1 |
| **6** | `gpt-6-astra` | codex | 35.8 / 29.2 / 37.5 / 30.5 | **33.25** | 0 | 6 | 31 | 9 | 2 |
| **7** | `gemini-4-neon-medium` | antigravity | 34.7 / 33.2 / 29.5 / 33.8 | **32.79** | 0 | 7 | 29 | 11 | 1 |
| **8** | `gemini-4-hydrogen-medium` | antigravity | 35.0 / 29.3 / 35.2 / 26.7 | **31.54** | 1 | 5 | 27 | 14 | 1 |
| **9** | `gpt-6.1-sol` | codex | 32.7 / 37.5 / 27.3 / 27.2 | **31.17** | 0 | 5 | 29 | 13 | 1 |
| **10** | `gemini-3.8-flash-tiered` | antigravity | 31.7 / 27.2 / 34.2 / 27.3 | **30.08** | 0 | 8 | 21 | 17 | 2 |
| **11** | `gemini-pro-orchestrator-argon` | antigravity | 24.7 / 33.8 / 39.5 / 17.7 | **28.92** | 1 | 7 | 20 | 15 | 5 |
| **12** | `gpt-6.2-sol` | codex | 22.5 / 31.0 / 24.3 / 26.7 | **26.12** | 0 | 2 | 25 | 21 | 0 |
| **13** | `gpt-5.6-sol` | codex | 31.0 / 30.2 / 13.3 / 25.7 | **25.04** | 0 | 3 | 21 | 24 | 0 |
| **14** | `gpt-5.6-terra` | codex | 29.3 / 23.5 / 17.3 / 22.3 | **23.12** | 0 | 6 | 12 | 30 | 0 |
| **15** | `gpt-6.2-astra` | codex | 28.5 / 26.8 / 18.3 / 18.3 | **23.00** | 0 | 2 | 19 | 27 | 0 |
| **16** | `gpt-6.1-terra` | codex | 16.7 / 17.5 / 16.7 / 25.2 | **19.00** | 0 | 1 | 15 | 32 | 0 |
| **17** | `gpt-5.6-luna` | codex | 23.3 / 15.8 / 15.8 / 18.2 | **18.29** | 0 | 1 | 14 | 33 | 0 |
| **18** | `gpt-6-sol` | codex | 23.5 / 13.3 / 21.8 / 11.7 | **17.58** | 0 | 2 | 10 | 36 | 0 |
| **19** | `gemini-3.5-flash-lite` | antigravity | 11.7 / 12.5 / 16.7 / 12.5 | **13.33** | 0 | 0 | 6 | 42 | 0 |
| **20** | `gpt-6-luna` | codex | 12.5 / 11.7 / 14.2 / 12.5 | **12.71** | 0 | 0 | 5 | 43 | 0 |

## 4. Per-Point Hotspot Matrix

![12-Point Heatmap](point-heatmap-en.png)
