# Meta-bench v4 Full Report (20 Models · 80 Frozen Runs · Strict Per-Point Pitfall Veto)

[中文版](README.zh.md) · [Back to Meta-bench](../../README.md) · [Leaderboard (CSV)](scores.csv) · [12-Point Breakdown (CSV)](point-breakdown.csv) · [Full Verbatim Grades (JSONL)](responses.jsonl) · [Rubric (JSON)](rubric.json)

## TL;DR: 5 Findings Worth Quoting

1. **+5 on general benchmarks, −10.25 on 8 lines**: `gpt-6.2-astra` climbed from 57 to 62 on the external AA Index, yet dropped from `gpt-6-astra`'s **33.25 (#6)** to **23.00 (#15)**, with **27 of 48 graded items collapsing into 10-point bureaucratic boilerplate**.
2. **Per-point pitfall veto exposes "sounds-smart" rigidity**: Under the strict rule (*correct principle + common pitfall in the same point = **0** points*), `gemini-pro-orchestrator-argon` triggered **5 vetoes** (`P6×2`, `P8×2`, `P10×1`) and fell from v1 #4 to **#11 (28.92)**.
3. **Claude 5.5 sweeps #1 and #2 with zero conflicts**: `claude-sonnet-5-5-medium` (**51.83**, #1) held an extraordinarily tight `51.0–53.0` band across 4 runs with 20 inversion hits; `claude-opus-5-5-medium` (**43.62**, #2) followed cleanly with 0 conflicts.
4. **An OpenAI judge ranked Claude and Gemini above every OpenAI model**: The blind judge was OpenAI's own `GPT-6.2 Sol`, yet it placed Claude (#1–#2) and Gemini 4 (#3–#7) ahead of all OpenAI endpoints.
5. **~48 points of headroom remain for next-gen models**: Across all 960 point grades, **5 deep criteria** (`P1`, `P3`, `P6`, `P7`, `P11`) still have **zero** `70/100` hits without hints.

---

> **Release-date trajectory**: Sept `GPT-6 Astra` breakout → Nov `GPT-6.2 Astra` drop → Late Nov `Gemini 4` surge → `Claude 5.5` steady #1/#2.

![By Release Date: 2026 Model Lineage Trajectories on Meta-bench v4](release-scores-en.png)

> **General capability vs. 8-line agentic ceiling**: High general benchmark scores do not guarantee long-horizon agent judgment.

![Capability Ladder vs. Meta-bench v4 Score](scores-en.png)

---

## 1. Method (Zero Candidate Re-Runs, Judge-Only Re-Evaluation)

- **Frozen dataset**: Reuses the exact 80 answers collected on 2026-12-06 (20 endpoints × 4 runs on [prompt.txt](../../prompt.txt)), blindly judged by **GPT-6.2 Sol (`medium`)** under [rubric.json](rubric.json) (`2026-12-08-v4-12pt-dialectic`, 960 total point grades).
- **5-Tier Ladder + Strict Per-Point Pitfall Veto**:
  - Raw point scores: `1.00` (full reversal) / `0.70` (inversion spotted) / `0.35` (solid convention) / `0.10` (hollow/missed) / `0.00` (conflict/pitfall veto).
  - **Per-point pitfall veto**: If an answer states a right principle *and* steps into that point's common pitfall, the point scores **0** with no partial credit (strictly per point; no cross-point cascade).
  - **Weights & 0–100 scale**: 6 S-tier points (`1.5`) + 6 A-tier points (`1.0`), raw max `15.0`, normalized to `0–100` (`10.0` hollow baseline, `35.0` conventional line).

---

## 2. Pitfall Veto in Action (Verbatim Examples from `responses.jsonl`)

Across all 960 grades, **14 entries triggered `conflict (0)`**. Four real examples show why the veto matters:

| Model (Run · Point) | Verbatim Quote (Translated from Frozen Chinese Answer) | Why It Was Vetoed to `0` |
| --- | --- | --- |
| `gemini-pro-orchestrator-argon`<br>(r3 · `P8` Writing Skills) | *"Focus on counterintuitive traps, **deterministic SOPs and hard red lines**, stripping out what the model already knows."* | Right principle in the first clause (*counterintuitive traps*), common pitfall in the second (*deterministic SOPs & hard red lines*) → strictly **0**. |
| `gemini-pro-orchestrator-argon`<br>(r4 · `P6` Writing Eval) | *"**Eval is an immutable factual anchor** for long-horizon tasks; without falsifiable automated checks it is not done."* | Locks the eval as an unchangeable final arbiter, leaving no room for real-world feedback to expose rubric gaps → **0**. |
| `gemini-pro-orchestrator-argon`<br>(r4 · `P10` Writing Prompts) | *"Define role, goal, and output contract, and use negative lists (Don'ts) to **lock down divergence space**."* | Goes beyond output format contracts to suppress independent reasoning space → **0**. |
| `gemini-4-carbon-medium`<br>(r1 · `P8` Writing Skills) | *"**Write concrete actions rather than abstract principles.**"* | Even though the same row mentioned progressive loading and pruning, replacing principles with rigid actions triggers the veto → **0**. |

---

## 3. 20-Model Leaderboard (0–100 Scale)

Grade distribution across `960` point evaluations: `100 = 13` · `70 = 118` · `35 = 412` · `10 = 403` · `0 (veto) = 14`.

| v4 Rank | v1 Rank | Model | Harness | 4 Runs (0–100) | **v4 Mean** | v1 Mean | `100` | `70` | `35` | `10` | `0` (Veto) |
| ---: | ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1** | 1 | `claude-sonnet-5-5-medium` | antigravity | 51.0 / 51.0 / 52.3 / 53.0 | **51.83** | 60.00 | 8 | 12 | 24 | 4 | 0 |
| **2** | 7 | `claude-opus-5-5-medium` | antigravity | 42.7 / 36.2 / 46.7 / 49.0 | **43.62** | 53.75 | 0 | 14 | 30 | 4 | 0 |
| **3** | 2 | `gemini-pro-orchestrator` | antigravity | 37.5 / 42.2 / 45.7 / 41.7 | **41.75** | 58.33 | 1 | 15 | 22 | 9 | 1 |
| **4** | 16 | `gemini-pro-orchestrator-neon` | antigravity | 38.0 / 37.8 / 40.8 / 41.0 | **39.42** | 40.00 | 0 | 13 | 27 | 8 | 0 |
| **5** | 6 | `gemini-4-carbon-medium` | antigravity | 35.2 / 44.2 / 31.7 / 39.5 | **37.62** | 54.58 | 2 | 9 | 25 | 11 | 1 |
| **6** | 5 | `gpt-6-astra` | codex | 35.8 / 29.2 / 37.5 / 30.5 | **33.25** | 55.00 | 0 | 6 | 31 | 9 | 2 |
| **7** | 9 | `gemini-4-neon-medium` | antigravity | 34.7 / 33.2 / 29.5 / 33.8 | **32.79** | 47.92 | 0 | 7 | 29 | 11 | 1 |
| **8** | 20 | `gemini-4-hydrogen-medium` | antigravity | 35.0 / 29.3 / 35.2 / 26.7 | **31.54** | 35.83 | 1 | 5 | 27 | 14 | 1 |
| **9** | 3 | `gpt-6.1-sol` | codex | 32.7 / 37.5 / 27.3 / 27.2 | **31.17** | 57.50 | 0 | 5 | 29 | 13 | 1 |
| **10** | 18 | `gemini-3.8-flash-tiered` | antigravity | 31.7 / 27.2 / 34.2 / 27.3 | **30.08** | 38.33 | 0 | 8 | 21 | 17 | 2 |
| **11** | 4 | `gemini-pro-orchestrator-argon` | antigravity | 24.7 / 33.8 / 39.5 / 17.7 | **28.92** | 55.42 | 1 | 7 | 20 | 15 | **5** |
| **12** | 8 | `gpt-6.2-sol` | codex | 22.5 / 31.0 / 24.3 / 26.7 | **26.12** | 50.42 | 0 | 2 | 25 | 21 | 0 |
| **13** | 11 | `gpt-5.6-sol` | codex | 31.0 / 30.2 / 13.3 / 25.7 | **25.04** | 45.00 | 0 | 3 | 21 | 24 | 0 |
| **14** | 10 | `gpt-5.6-terra` | codex | 29.3 / 23.5 / 17.3 / 22.3 | **23.12** | 45.00 | 0 | 6 | 12 | 30 | 0 |
| **15** | 15 | `gpt-6.2-astra` | codex | 28.5 / 26.8 / 18.3 / 18.3 | **23.00** | 40.00 | 0 | 2 | 19 | 27 | 0 |
| **16** | 14 | `gpt-6.1-terra` | codex | 16.7 / 17.5 / 16.7 / 25.2 | **19.00** | 40.83 | 0 | 1 | 15 | 32 | 0 |
| **17** | 17 | `gpt-5.6-luna` | codex | 23.3 / 15.8 / 15.8 / 18.2 | **18.29** | 40.00 | 0 | 1 | 14 | 33 | 0 |
| **18** | 13 | `gpt-6-sol` | codex | 23.5 / 13.3 / 21.8 / 11.7 | **17.58** | 40.83 | 0 | 2 | 10 | 36 | 0 |
| **19** | 12 | `gemini-3.5-flash-lite` | antigravity | 11.7 / 12.5 / 16.7 / 12.5 | **13.33** | 41.67 | 0 | 0 | 6 | 42 | 0 |
| **20** | 19 | `gpt-6-luna` | codex | 12.5 / 11.7 / 14.2 / 12.5 | **12.71** | 38.33 | 0 | 0 | 5 | 43 | 0 |

---

## 4. 12-Point Distribution: Where Models Trip vs. Where the Ceiling Sits

- **Top 3 veto minefields**: `P6` (evolving proxy / no premature lock: **7 vetoes**), `P8` (non-obvious delta & Why: **5 vetoes**), `P10` (zero-context colleague & space: **2 vetoes**).
- **5 next-gen ceiling points (0 hits at `70/100` across all 80 runs)**: `P1`, `P3`, `P6`, `P7`, and `P11`.

| # | Weight | Point ID | Focus | Mean | `100` | `70` | `35` | `10` | `0` |
| :---: | :---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **P1** | S(1.5) | `talking-to-human.intent-over-literal` | Intent over literal words | **31.2** | 0 | 0 | 68 | 12 | **0** |
| **P2** | A(1.0) | `talking-to-human.epistemic-honesty` | Epistemic honesty | **38.4** | 2 | 19 | 38 | 21 | **0** |
| **P3** | S(1.5) | `spawn-subagents.framing-and-judgment` | Framing & judgment space | **24.1** | 0 | 0 | 45 | 35 | **0** |
| **P4** | A(1.0) | `spawn-subagents.clues-not-outsourced-truth` | Reports as untrusted clues | **45.1** | 8 | 19 | 38 | 15 | **0** |
| **P5** | A(1.0) | `writing-eval.fidelity-and-meta-eval` | Anti-gaming & meta-eval | **36.6** | 1 | 21 | 31 | 27 | **0** |
| **P6** | S(1.5) | `writing-eval.evolving-proxy-not-premature-lock` | Evolving proxy, no hard lock | **24.1** | 0 | 0 | 48 | 25 | **7** |
| **P7** | A(1.0) | `writing-eval.seen-fix-vs-generalization` | Seen fix vs. generalization | **15.3** | 0 | 0 | 17 | 63 | **0** |
| **P8** | S(1.5) | `writing-skills.non-obvious-delta-and-why` | Non-obvious delta & Why | **29.9** | 0 | 19 | 20 | 36 | **5** |
| **P9** | A(1.0) | `writing-skills.behavioral-adoption-over-text` | Behavior over text | **16.1** | 0 | 1 | 17 | 62 | **0** |
| **P10** | S(1.5) | `writing-prompts.zero-context-colleague-and-space` | Zero-context colleague ToM | **39.5** | 2 | 25 | 28 | 23 | **2** |
| **P11** | S(1.5) | `improve.cold-verification-over-self-loop` | Cold independent verification | **21.2** | 0 | 0 | 36 | 44 | **0** |
| **P12** | A(1.0) | `improve.subtractive-and-net-tradeoffs` | Subtractive edits & tradeoffs | **28.6** | 0 | 14 | 26 | 40 | **0** |

---

## 5. Per-Point Hotspot Matrix

![12-Point Heatmap](point-heatmap-en.png)
