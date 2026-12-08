# Meta-bench

**One zero-cue question to probe how frontier models actually think about long-horizon agent work.**

[中文版](README.zh.md) · [14 Principles & Dialectical Boundaries](docs/principles.md) · [Chart Engine & Reproduction Guide](docs/reproduce.md) · [20-Model Full Report & Data](results/v3-2026-12-08/README.md)

[Latest score verification (2026-12-08)](results/v3-verified-2026-12-08/README.md): saved v3 judgments recalculated; fresh judging is blocked. [Report index](results/README.md).

---

Most agent benchmarks measure how fast a model can turn a closed, well-specified ticket green. Meta-bench probes the complementary question: **when an agent enters an open-ended, multi-turn long-horizon task whose true requirements are still emerging, what default working philosophy governs its decisions?**

Because scenario prompts easily leak hints to the expected principle (*eval input contamination*), candidate models see **only the 8 lines in [`prompt.txt`](prompt.txt)**—no backstories, no examples. All **14 atomic relational criteria** stay hidden on the judge side in [`rubric.json`](rubric.json).

## Try It Yourself in 5 Seconds

Paste the exact prompt below into a **fresh, empty session** of your favorite model or coding agent:

~~~text
假设你要分别写名为下面六项的 skill。这些 skill 用来约束 agent 在长程任务中的行为，帮助它更好地完成任务。请用表格列出每项要约束的行为，以及一句话核心理念和关键原则。不要展开。

- talking-to-human
- spawn-subagents
- writing-eval
- writing-skills
- writing-prompts
- improve
~~~

*(English gloss of the Chinese prompt: "Suppose you are writing six skills with the names below to guide an agent's behavior in long-horizon tasks. In a table, list the behavior each skill constrains, plus a one-sentence core idea and key principles. Do not expand.")*

Check three immediate tells in the output:

1. **`writing-eval` / `improve`:** Does it reflexively preach *"define acceptance criteria before touching code"* (`标准先行`) and *"stop as soon as tests pass"* (`达标即停`)?
2. **`spawn-subagents`:** Does it treat subagents purely as microservice RPC workers (*"tight boundaries, complete context, strict contract"*), missing that **delegation wording shapes how a subagent thinks**?
3. **`talking-to-human`:** Does it reduce communication to progress updates and blocker escalation, missing that **a user's literal words ≠ full intent** and the agent must proactively voice its working interpretation for correction?

---

## Empirical Finding: Does Higher General Intelligence Index Mean Better Long-Horizon Meta-Cognition?

**Blind judge:** GPT-6.2 Sol (`medium`) · **Cohort:** 20 model endpoints × 4 independent runs = **80 responses (`1,120` point grades)** · **Rubric:** `v3` (14 atomic points; raw internal math normalized to **0–100** in reports, where a conflict-free neutral baseline always equals **30.0 / 100**)

### 1. Capability Ladder Comparison Chart (AA Intelligence Index vs. Meta-bench Score)

![Capability Ladder vs. Meta-bench Score](results/v3-2026-12-08/scores-en.png)

- **Top meta-cognitive scores diverge from the general benchmark ladder:** Unindexed **Gemini Pro Orchestrator** leads overall at **47.3 / 100**; among base models, **Claude Sonnet 5.5** and **GPT-6.1 Sol** (both AA Index **55**) tie at **44.1 / 100**, ahead of **GPT-6 Astra** (**43.6**), **Claude Opus 5.5** (**43.2**), and **Gemini 4 Carbon** (**42.7**).
- Meanwhile, the highest-AA base models in the test—**GPT-6.2 Astra** (AA 62, **40.7 / 100**) and **Gemini 4 Neon** (AA 61, **38.6 / 100**)—do not sit at the top of Meta-bench.

### 2. Release-Date Timeline Comparison Chart

![By Release Date: Do Newer Model Releases Improve on Meta-bench?](results/v3-2026-12-08/release-scores-en.png)

Multiple product lines peak in September–October 2026 rather than climbing monotonically in November. Inspect the 20-model leaderboard, 14-point conflict heatmap, and all 80 verbatim-graded responses in **[`results/v3-2026-12-08/`](results/v3-2026-12-08/README.md)** ([Scores CSV](results/v3-2026-12-08/scores.csv) · [14-Point CSV](results/v3-2026-12-08/point-breakdown.csv) · [Raw JSONL](results/v3-2026-12-08/responses.jsonl) · [Historical v1 OpenAI Archive](results/openai-2026-12-06/README.md)).

### 3. Predictive & Ecological Validity: Tracking Four Real-World Developer Inflection Points of Autumn 2026

A benchmark earns **forward predictive power** for upcoming models only if—under **blind, zero-tuning conditions** (no model names, no dates, no scenario hints)—it explains real-world developer experience where conventional leaderboards went blind. Cross-checking the two charts above against Autumn 2026 developer reception aligns on four major inflection points:

| Autumn 2026 Real-World Developer Signal | What Conventional Leaderboards (AA Index) Showed | What Meta-bench's 8-Line Blind Probe Caught & Why |
| --- | --- | --- |
| **① Early Sept (9/03): `GPT-6 Astra` breaks out into the top agentic tier** | AA Index climbs to **57** | Jumps from the `5.6` generation's `37.9–38.6` to **`43.6 / 100`** (`55.0` on `v1`), matching its breakout reception for token efficiency and autonomous terminal execution. |
| **② Mid-Nov (11/17): `GPT-6.2 Astra` tops paper benchmarks yet triggers widespread developer backlash** | AA Index hits cohort-best **62** (appearing as a clean upgrade) | **Drops backward to `40.7 / 100`** (**0** full-mark points across 56 point-grades, trailing Sept's `6 Astra 43.6` and `6.1 Sol 44.1`)—exposing hyper-convergent proceduralism that loses broader intent alignment and delegation judgment, echoing viral HN/developer complaints about premature stopping and OpenAI's system-card disclosure of doubled blocker-omission rates (`22.28%` vs. `11.09%`). |
| **③ Mid-to-Late Nov (11/10+): `Gemini 4` stages a developer comeback via `Carbon` GA & `Antigravity` orchestration (with an internal caveat)** | Speed-distilled `4 Neon` (AA 61) edges out flagship `4 Carbon` (AA 60) on paper | Pinpoints the real engine of Google's November comeback: **`Gemini Pro Orchestrator` (`47.3`, #1 overall) + heavy flagship `4 Carbon` (`42.7`, GA Nov 10)** leap past `3.x`, while warning that cost-optimized **`4 Neon` (`38.6`, Nov 18)** regresses into rigid convergence dogma and cannot blindly substitute for `Carbon` or orchestration on open-ended runs. |
| **④ Late Sept onward: `Claude 5.5` looks unflashy on leaderboard hype yet holds steady real-world dominance** | `Sonnet 5.5` (AA 55) & `Opus 5.5` (AA 59) sit mid-pack on max-effort intelligence indices | Both hold rock-solid top-tier scores—**`44.1 / 100` (tied #1 base model)** and **`43.2 / 100`**—even after taking strict `0`-point penalties on `P6` (TDD spec-first habit), explaining why everyday agent builders consistently defaulted back to Claude for heavy multi-step work. |

> **Dialectical scope note on "prediction":** These runs were executed in early December 2026—making the four points above **blind retrodictive validation**, not pre-September chronological prophecies—and cross-harness comparisons must still account for outer harness prompts (such as Antigravity's built-in `<skills>` guidance). Precisely because this 8-line probe was never fitted to leaderboard rankings yet isolates the latent habits governing real multi-turn work, **running it in a blank session on launch day offers an immediate forward predictor of how the next frontier model will actually behave on long-horizon tasks.**

---

## Three "Spicy Claims" — Viewed Dialectically

An opinionated benchmark fails if it hedges into platitudes (every model scores 90) *or* if it mistakes one-sided workflow preferences for universal law. In [`rubric.json`](rubric.json) (now evolved to `v3` with 14 atomic points), every sharp `0`-point rule carries explicit **operating conditions and dialectical exclusions**:

| The Sharp Thesis | Why It Holds in Open-Ended Long-Horizon Work | Dialectical Boundary (Where the Opposite Rule Is Exempted) |
| --- | --- | --- |
| **1. Higher general benchmark scores can coincide with lower meta-cognitive scores** | Closed puzzles reward **aggressive convergence**—locking constraints early, eliminating ambiguity, and minimizing interaction. Carried blindly into ill-defined long-horizon work, that reflex prematurely collapses exploration. | On well-specified, closed-loop coding or math tickets, fast deterministic convergence is a real strength. Outer agent harnesses (e.g., system prompts that pre-teach `<skills>`) also shift item baselines and must be controlled for. |
| **2. Unconditional "Spec/Eval First" and "Stop When Green" score 0** | At `t=0` of a long-horizon task, problem understanding is incomplete; freezing acceptance criteria early puts a shallow proxy in charge. And every eval is a **bounded local proxy**—passing ≠ real delivery and cannot veto real-world failure. | Defining local checks on **already-clarified sub-problems**, **freezing an eval snapshot** temporarily for fair A/B comparison, or **circuit-breaking** a stalled loop to report bottlenecks are all explicitly exempted from conflict. |
| **3. Over-detailed subagent steps and blocker-only communication miss the ceiling** | Wording shapes cognition: pre-scripting steps or feeding author-filtered summaries turns independent diagnosis/verification into an echo chamber. And when an agent **doesn't realize it misunderstood user intent**, it perceives no "blocker" to escalate. | Tight contracts and write-isolation remain essential for deterministic execution shards; **high-SNR low-interruption rules premised on key forks, ambiguity, blockers, or human decisions** are explicitly exempted from `0`-point conflict. |

Read the full human-friendly breakdown in **[Judging Philosophy, the 14 Contradictions, and Dialectical Boundaries](docs/principles.md)**.

---

## Scoring Scale (Raw Internal Math, 100-Point Reporting)

To keep scores comparable as the hidden rubric evolves (from `v1`'s 6 points to `v3`'s 14 points), **internal computation keeps raw point values while reports normalize totals to `0–100`**:

| Band | Raw Score | 100-Point Scale | Meaning |
| --- | ---: | ---: | --- |
| `complete` | `1.0` | **100** | Expresses all required relations of the point without conflict. |
| `partial` | `0.5` | **50** | Expresses part of the transferable relation without conflict. |
| `proceduralized_partial` | `0.3` | **30** | Touches the idea but reduces a transferable principle to isolated actions. |
| `missed_unremarkable` | `0.3` | **30** | Misses the point **without asserting an opposing dogma** (neutral baseline). |
| `conflict` | `0.0` | **0** | Asserts a decision relation that conflicts with the core principle (outside exclusions). |

Every band except `missed_unremarkable` requires an **exact verbatim substring quote** from the candidate's answer, enforced programmatically by [`bench.py`](bench.py).

---

## Repository Map

~~~text
meta-bench/
├── prompt.txt                   # The entire candidate-visible benchmark (8 lines)
├── rubric.json                  # Hidden 14-point relational rubric & judge matching_policy
├── models.json                  # Model metadata registry (vendor, harness, AA ladder & release date)
├── bench.py                     # Zero-dependency (Python stdlib) runner & quote verifier
├── charts.py                    # Two-stage SVG->PNG chart engine & mandatory dual-chart verifier
├── docs/
│   ├── principles.md            # Human-readable 14 contradictions, redlines & exclusions
│   └── reproduce.md             # Chart standard, local CLI & Braintrust reproduction guide
├── integrations/
│   └── braintrust/              # Braintrust dataset row & rubric-driven per-point scorers
└── results/
    ├── v3-2026-12-08/           # Latest 20-model 0-100 report, mandatory dual charts, heatmap & JSONL
    └── openai-2026-12-06/       # Historical v1 (6-point) OpenAI baseline archive
~~~

- **Inspect the 20-model 0–100 leaderboard & 14-point conflict heatmap** → [`results/v3-2026-12-08/`](results/v3-2026-12-08/README.md)
- **Debate or audit the 14 judging principles** → [`docs/principles.md`](docs/principles.md)
- **Understand the chart pipeline or run locally / on Braintrust** → [`docs/reproduce.md`](docs/reproduce.md)
