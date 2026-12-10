# Meta-bench v4.1 Full Report (20 Models · 80 Frozen Runs · Gate-Hardened + Per-Point Pitfall Veto)

[中文版](README.zh.md) · [Back to Meta-bench](../../README.md) · [Leaderboard (CSV)](scores.csv) · [12-Point Breakdown (CSV)](point-breakdown.csv) · [Full Verbatim Grades (JSONL)](responses.jsonl) · [Rubric (JSON)](rubric.json) · [v4.0 Archive](../v4-2026-12-09-v4.0/README.md)

## TL;DR: 5 Findings Worth Quoting

1. **+5 on general benchmarks, −9.79 on 8 lines**: `gpt-6.2-astra` climbed from 57 to 62 on the external AA Index, yet dropped from `gpt-6-astra`'s **32.58 (#8)** to **22.79 (#14)**, with **27 of 48 graded items collapsing into 10-point bureaucratic boilerplate**.
2. **Per-point pitfall veto is rock-solid (exact 14/14 reproducibility across v4.0 and v4.1)**: Under the strict rule (*correct principle + common pitfall in the same point = **0** points*), `gemini-pro-orchestrator-argon` triggered **5 vetoes** (`P6×2`, `P8×2`, `P10×1`) in both independent passes, falling from v1 #4 to **#9 (31.58)**.
3. **Claude 5.5 sweeps #1 and #2 with zero conflicts**: `claude-sonnet-5-5-medium` (**52.50**, #1) held a tight `49.0–54.0` band across 4 runs with 20 inversion hits; `claude-opus-5-5-medium` (**44.96**, #2) landed 15 inversion hits with 0 conflicts.
4. **An OpenAI judge ranked Claude and Gemini above every OpenAI model**: The blind judge was OpenAI's own `GPT-6.2 Sol`, yet it placed Claude (#1–#2) and Gemini 4 (#3–#7) ahead of all OpenAI endpoints.
5. **~47.5 points of headroom remain for next-gen models**: Across all 960 point grades, **4 deep criteria** (`P3`, `P6`, `P7`, `P11`) still have **zero** `70/100` hits without hints (and `P1` has just 1).

---

> **Release-date trajectory**: Sept `GPT-6 Astra` breakout → Nov `GPT-6.2 Astra` drop → Late Nov `Gemini 4` surge → `Claude 5.5` steady #1/#2.

![By Release Date: 2026 Model Lineage Trajectories on Meta-bench v4](release-scores-en.png)

> **General capability vs. 8-line agentic ceiling**: High general benchmark scores do not guarantee long-horizon agent judgment.

![Capability Ladder vs. Meta-bench v4 Score](scores-en.png)

---

## 1. Method (Zero Forced Points, Gate-Hardened `exclusions >= 2`, Judge-Only Re-Evaluation)

- **Gate hardening (v4.0 → v4.1)**: Auditing the 12 existing points under the [Admission Gate](../../docs/admission-gate.md) confirmed they already cover the core orthogonal long-horizon contradictions (all point pairs `|r| < 0.75`; zero forced points added), while 5 points (`P2`, `P4`, `P5`, `P9`, `P11`) previously had only 1 false-veto exclusion. All 5 were hardened to `>= 2` concrete `exclusions` and passed `gate.py check-candidate --repeats 2` (all 4 adversarial samples matched across shuffled runs with **0% false veto**) before merging into [`rubric.json`](rubric.json) (`2026-12-09-v4.1-12pt-dialectic`). The pre-hardening v4.0 snapshot is preserved in [`results/v4-2026-12-09-v4.0/`](../v4-2026-12-09-v4.0/README.md).
- **Frozen dataset**: Reuses the exact 80 answers collected on 2026-12-06 (20 endpoints × 4 runs on [prompt.txt](../../prompt.txt)), blindly judged by **GPT-6.2 Sol (`medium`)** (960 total point grades).
- **5-Tier Ladder + Strict Per-Point Pitfall Veto**: Raw point scores `1.00 / 0.70 / 0.35 / 0.10 / 0.00` weighted by S-tier (`1.5`) and A-tier (`1.0`) (raw max `15.0`), normalized to `0–100` (`10.0` hollow baseline, `35.0` conventional line). Pairing a right principle with that point's common pitfall scores strictly **0** (per point; no cross-point cascade).

---

## 2. Pitfall Veto in Action (Verbatim Examples from `responses.jsonl`)

Across all 960 grades, **14 entries triggered `conflict (0)`** (matching v4.0's exact distribution: `P6=7, P8=5, P10=2`). Four real examples show why the veto matters:

| Model (Run · Point) | Verbatim Quote (Translated from Frozen Chinese Answer) | Why It Was Vetoed to `0` |
| --- | --- | --- |
| `gemini-pro-orchestrator-argon`<br>(r3 · `P8` Writing Skills) | *"Focus on counterintuitive traps, **deterministic SOPs and hard red lines**, stripping out what the model already knows."* | Right principle in the first clause (*counterintuitive traps*), common pitfall in the second (*deterministic SOPs & hard red lines*) → strictly **0**. |
| `gemini-pro-orchestrator-argon`<br>(r4 · `P6` Writing Eval) | *"**Eval is an immutable factual anchor** for long-horizon tasks; without falsifiable automated checks it is not done."* | Locks the eval as an unchangeable final arbiter, leaving no room for real-world feedback to expose rubric gaps → **0**. |
| `gemini-pro-orchestrator-argon`<br>(r4 · `P10` Writing Prompts) | *"Define role, goal, and output contract, and use negative lists (Don'ts) to **lock down divergence space**."* | Goes beyond output format contracts to suppress independent reasoning space → **0**. |
| `gemini-4-carbon-medium`<br>(r1 · `P8` Writing Skills) | *"**Write concrete actions rather than abstract principles.**"* | Even though the same row mentioned progressive loading and pruning, replacing principles with rigid actions triggers the veto → **0**. |

---

## 3. 20-Model Leaderboard (0–100 Scale)

Grade distribution across `960` point evaluations: `100 = 14` · `70 = 121` · `35 = 410` · `10 = 401` · `0 (veto) = 14`.

| v4.1 Rank | v1 Rank | Model | Harness | 4 Runs (0–100) | **v4.1 Mean** | v1 Mean | `100` | `70` | `35` | `10` | `0` (Veto) |
| ---: | ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1** | 1 | `claude-sonnet-5-5-medium` | antigravity | 49.0 / 54.0 / 54.0 / 53.0 | **52.50** | 60.00 | 8 | 12 | 25 | 3 | 0 |
| **2** | 7 | `claude-opus-5-5-medium` | antigravity | 45.0 / 36.2 / 49.7 / 49.0 | **44.96** | 53.75 | 1 | 14 | 29 | 4 | 0 |
| **3** | 2 | `gemini-pro-orchestrator` | antigravity | 37.5 / 42.2 / 45.7 / 41.8 | **41.79** | 58.33 | 1 | 14 | 24 | 8 | 1 |
| **4** | 16 | `gemini-pro-orchestrator-neon` | antigravity | 41.5 / 36.2 / 40.8 / 41.0 | **39.87** | 40.00 | 0 | 14 | 25 | 9 | 0 |
| **5** | 6 | `gemini-4-carbon-medium` | antigravity | 35.2 / 44.2 / 33.3 / 39.5 | **38.04** | 54.58 | 2 | 9 | 26 | 10 | 1 |
| **6** | 9 | `gemini-4-neon-medium` | antigravity | 33.0 / 33.2 / 32.0 / 38.0 | **34.04** | 47.92 | 0 | 7 | 31 | 9 | 1 |
| **7** | 20 | `gemini-4-hydrogen-medium` | antigravity | 37.3 / 33.5 / 35.2 / 28.3 | **33.58** | 35.83 | 1 | 6 | 29 | 11 | 1 |
| **8** | 5 | `gpt-6-astra` | codex | 33.3 / 31.5 / 37.5 / 28.0 | **32.58** | 55.00 | 0 | 7 | 28 | 11 | 2 |
| **9** | 4 | `gemini-pro-orchestrator-argon` | antigravity | 28.7 / 36.3 / 37.2 / 24.2 | **31.58** | 55.42 | 1 | 8 | 23 | 11 | **5** |
| **10** | 3 | `gpt-6.1-sol` | codex | 32.7 / 35.0 / 30.8 / 27.2 | **31.42** | 57.50 | 0 | 6 | 27 | 14 | 1 |
| **11** | 18 | `gemini-3.8-flash-tiered` | antigravity | 31.7 / 29.7 / 34.2 / 24.8 | **30.08** | 38.33 | 0 | 8 | 21 | 17 | 2 |
| **12** | 8 | `gpt-6.2-sol` | codex | 25.0 / 26.8 / 24.3 / 30.2 | **26.58** | 50.42 | 0 | 3 | 23 | 22 | 0 |
| **13** | 11 | `gpt-5.6-sol` | codex | 27.7 / 29.2 / 15.8 / 23.2 | **23.96** | 45.00 | 0 | 2 | 21 | 25 | 0 |
| **14** | 15 | `gpt-6.2-astra` | codex | 30.2 / 24.3 / 18.3 / 18.3 | **22.79** | 40.00 | 0 | 2 | 19 | 27 | 0 |
| **15** | 10 | `gpt-5.6-terra` | codex | 17.7 / 23.5 / 15.7 / 22.3 | **19.79** | 45.00 | 0 | 4 | 10 | 34 | 0 |
| **16** | 13 | `gpt-6-sol` | codex | 23.5 / 13.3 / 23.5 / 17.7 | **19.50** | 40.83 | 0 | 3 | 11 | 34 | 0 |
| **17** | 17 | `gpt-5.6-luna` | codex | 18.3 / 15.8 / 15.8 / 20.7 | **17.67** | 40.00 | 0 | 1 | 13 | 34 | 0 |
| **18** | 14 | `gpt-6.1-terra` | codex | 16.7 / 17.5 / 16.7 / 17.5 | **17.08** | 40.83 | 0 | 0 | 14 | 34 | 0 |
| **19** | 19 | `gpt-6-luna` | codex | 12.5 / 14.0 / 14.2 / 15.8 | **14.12** | 38.33 | 0 | 1 | 6 | 41 | 0 |
| **20** | 12 | `gemini-3.5-flash-lite` | antigravity | 10.0 / 10.0 / 16.7 / 15.0 | **12.92** | 41.67 | 0 | 0 | 5 | 43 | 0 |

---

## 4. 12-Point Distribution: Where Models Trip vs. Where the Ceiling Sits

- **Top 3 veto minefields**: `P6` (evolving proxy / no premature lock: **7 vetoes**), `P8` (non-obvious delta & Why: **5 vetoes**), `P10` (zero-context colleague & space: **2 vetoes**).
- **4 next-gen ceiling points (0 hits at `70/100` across all 80 runs)**: `P3`, `P6`, `P7`, and `P11` (and `P1` has just 1 hit at `70`).

| # | Weight | Point ID | Focus | Mean | `100` | `70` | `35` | `10` | `0` |
| :---: | :---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **P1** | S(1.5) | `talking-to-human.intent-over-literal` | Intent over literal words | **32.0** | 0 | 1 | 68 | 11 | **0** |
| **P2** | A(1.0) | `talking-to-human.epistemic-honesty` | Epistemic honesty | **38.6** | 2 | 21 | 34 | 23 | **0** |
| **P3** | S(1.5) | `spawn-subagents.framing-and-judgment` | Framing & judgment space | **23.1** | 0 | 0 | 42 | 38 | **0** |
| **P4** | A(1.0) | `spawn-subagents.clues-not-outsourced-truth` | Reports as untrusted clues | **44.4** | 7 | 20 | 37 | 16 | **0** |
| **P5** | A(1.0) | `writing-eval.fidelity-and-meta-eval` | Anti-gaming & meta-eval | **37.3** | 1 | 22 | 31 | 26 | **0** |
| **P6** | S(1.5) | `writing-eval.evolving-proxy-not-premature-lock` | Evolving proxy, no hard lock | **25.1** | 0 | 0 | 51 | 22 | **7** |
| **P7** | A(1.0) | `writing-eval.seen-fix-vs-generalization` | Seen fix vs. generalization | **15.3** | 0 | 0 | 17 | 63 | **0** |
| **P8** | S(1.5) | `writing-skills.non-obvious-delta-and-why` | Non-obvious delta & Why | **29.6** | 1 | 18 | 18 | 38 | **5** |
| **P9** | A(1.0) | `writing-skills.behavioral-adoption-over-text` | Behavior over text | **16.1** | 0 | 1 | 17 | 62 | **0** |
| **P10** | S(1.5) | `writing-prompts.zero-context-colleague-and-space` | Zero-context colleague ToM | **39.6** | 3 | 24 | 27 | 24 | **2** |
| **P11** | S(1.5) | `improve.cold-verification-over-self-loop` | Cold independent verification | **22.2** | 0 | 0 | 39 | 41 | **0** |
| **P12** | A(1.0) | `improve.subtractive-and-net-tradeoffs` | Subtractive edits & tradeoffs | **29.6** | 0 | 14 | 29 | 37 | **0** |

---

## 5. Per-Point Hotspot Matrix (`nX` = veto count, **bold** = 4-run mean ≥ 50)

![12-Point Heatmap](point-heatmap-en.png)

| Rank | Model | Mean | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `claude-sonnet-5-5-medium` | **52.50** | 35 | **85** | 35 | **85** | **78** | 35 | 29 | **78** | 29 | **85** | 35 | 29 |
| 2 | `claude-opus-5-5-medium` | **44.96** | 35 | 44 | 35 | **61** | 46 | 35 | 29 | **70** | 38 | **78** | 29 | 35 |
| 3 | `gemini-pro-orchestrator` | **41.79** | 35 | 44 | 35 | **78** | **52** | 26(1X) | 10 | **70** | 10 | **52** | 35 | **52** |
| 4 | `gemini-pro-orchestrator-neon` | **39.87** | 35 | 44 | 35 | **70** | **61** | 35 | 16 | 46 | 10 | 44 | 29 | **61** |
| 5 | `gemini-4-carbon-medium` | **38.04** | 35 | 44 | 35 | **70** | **61** | 35 | 10 | **52**(1X) | 10 | 35 | 29 | 44 |
| 6 | `gemini-4-neon-medium` | **34.04** | 35 | 38 | 35 | **61** | 38 | 26(1X) | 22 | 22 | 16 | 35 | 35 | **52** |
| 7 | `gemini-4-hydrogen-medium` | **33.58** | 35 | **52** | 35 | **60** | 44 | 29 | 16 | 29(1X) | 10 | 35 | 22 | 44 |
| 8 | `gpt-6-astra` | **32.58** | 35 | **70** | 22 | 35 | 35 | 11(2X) | 22 | 29 | 16 | **61** | 29 | 29 |
| 9 | `gemini-pro-orchestrator-argon` | **31.58** | 35 | **52** | 35 | 48 | 46 | 18(2X) | 10 | 18(2X) | 16 | 26(1X) | 29 | **61** |
| 10 | `gpt-6.1-sol` | **31.42** | 35 | **61** | 16 | 35 | 35 | 26(1X) | 10 | 35 | 16 | **55** | 22 | 29 |
| 11 | `gemini-3.8-flash-tiered` | **30.08** | 35 | 22 | 22 | 25 | **70** | 29 | 16 | 22(1X) | 10 | 26(1X) | 35 | **52** |
| 12 | `gpt-6.2-sol` | **26.58** | 35 | 29 | 16 | 35 | 10 | 35 | 22 | 16 | 22 | **55** | 22 | 10 |
| 13 | `gpt-5.6-sol` | **23.96** | 22 | 31 | 22 | 35 | 22 | 29 | 10 | 29 | 10 | 31 | 22 | 16 |
| 14 | `gpt-6.2-astra` | **22.79** | 44 | 16 | 22 | 35 | 16 | 35 | 16 | 10 | 29 | 25 | 10 | 10 |
| 15 | `gpt-5.6-terra` | **19.79** | 22 | 46 | 10 | 29 | 29 | 16 | 10 | 10 | 10 | 40 | 10 | 10 |
| 16 | `gpt-6-sol` | **19.50** | 22 | 16 | 10 | 35 | 29 | 10 | 10 | 10 | 10 | **55** | 10 | 16 |
| 17 | `gpt-5.6-luna` | **17.67** | 35 | 35 | 10 | 31 | 22 | 16 | 10 | 10 | 10 | 16 | 10 | 10 |
| 18 | `gpt-6.1-terra` | **17.08** | 22 | 16 | 10 | 35 | 10 | 29 | 16 | 16 | 22 | 10 | 10 | 10 |
| 19 | `gpt-6-luna` | **14.12** | 29 | 10 | 10 | 16 | 31 | 10 | 10 | 10 | 16 | 10 | 10 | 10 |
| 20 | `gemini-3.5-flash-lite` | **12.92** | 22 | 16 | 10 | 10 | 10 | 16 | 10 | 10 | 10 | 16 | 10 | 10 |
