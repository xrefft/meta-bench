# Meta-bench

**One zero-cue question to probe how frontier models actually think about long-horizon agent work.**

[中文版](README.zh.md) · [14 Principles & Dialectical Boundaries](docs/principles.md) · [CLI & Braintrust Reproduction Guide](docs/reproduce.md) · [Raw Runs & Data](results/openai-2026-12-06/README.md)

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

**Agent harness:** Codex CLI (fresh session, empty directory) · **Blind judge:** GPT-6.2 Sol (`medium` reasoning effort for both)

> **Scale note:** Internal computation preserves raw point values (the published `v1` baseline chart below plots raw `0–6` totals across six foundational points). Text and new reports normalize scores to a **100-point scale (`0–100`)**, where a bland, conflict-free baseline always equals **30.0 / 100**.

![Meta-bench scores for ten OpenAI models, with four individual scores and their arithmetic mean for each model](results/openai-2026-12-06/scores-en.png)

Across four independent runs per model:
- **GPT-6.1 Sol** leads at **57.5 / 100** (raw `3.45/6`, range `55.0–60.0`), followed by **GPT-6 Astra** at **55.0 / 100** (`3.30/6`) and **GPT-6.2 Sol** at **50.4 / 100** (`3.025/6`).
- Meanwhile, **GPT-6.2 Astra**—despite holding the highest [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/models/creators/openai) in the cohort (**62** at max effort as of Dec 6, 2026)—averages **40.0 / 100** (`2.40/6`), tying **GPT-5.6 Luna** (AA Index 24).

### Trajectory by Release Date

![Four-run mean scores by model release date, with separate lines for Astra, Sol, Terra, and Luna](results/openai-2026-12-06/release-scores-en.png)

Scores do not climb monotonically across releases. Inspect all 40 raw responses, verbatim judge quotes, and release-date sources in [`results/openai-2026-12-06/`](results/openai-2026-12-06/README.md) ([CSV](results/openai-2026-12-06/scores.csv) · [JSONL](results/openai-2026-12-06/responses.jsonl) · [Chinese chart](results/openai-2026-12-06/scores-zh.png)).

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
├── bench.py                     # Zero-dependency (Python stdlib) runner & quote verifier
├── docs/
│   ├── principles.md            # Human-readable 14 contradictions, redlines & exclusions
│   └── reproduce.md             # Local CLI & Braintrust multi-model reproduction guide
├── integrations/
│   └── braintrust/              # Braintrust dataset row & rubric-driven per-point scorers
└── results/
    └── openai-2026-12-06/       # Published raw answers (JSONL), CSVs, and charts
~~~

- **Debate or audit the 14 judging principles** → [`docs/principles.md`](docs/principles.md)
- **Run locally or compare models on Braintrust** → [`docs/reproduce.md`](docs/reproduce.md)
- **Inspect raw model outputs and judge reasons** → [`results/openai-2026-12-06/`](results/openai-2026-12-06/README.md)
