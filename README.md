# Meta-bench

**Why does a newer model with a +5 higher benchmark score feel dumber on long-running agent work?**

One **8-line, zero-hint prompt** in a blank session. In 30 seconds, it separates models that recite bureaucratic boilerplate or lock themselves into rigid SOP traps from models that actually see **the counterintuitive failure modes of long-horizon agent work**.

> **At a glance**: `20` frontier endpoints · `80` frozen runs · blindly judged by `GPT-6.2 Sol` · **4/4** real-world 2026 release shifts matched · **Strict per-point pitfall veto** (right principle + common pitfall = **0 points**) · All 12 points pass `gate.py` anti-false-veto admission checks (`exclusions >= 2`)

[中文版](README.zh.md) · [Full v4.1 Report & 80 Answers](results/v4-12pt/README.md) · [Auto-Generation & Eval Mechanism](docs/generative-mechanism.md) · [4-Shift Essay](docs/astra-forecast.md) · [Scoring Philosophy](docs/principles.md) · [Reproduce](docs/reproduce.md)

---

## At a Glance: Four Real-World Release Shifts in Two Charts

> **The timeline**: Sept `GPT-6 Astra` breaks out → Nov `GPT-6.2 Astra` drops **−9.79 pts** → Late Nov `Gemini 4` surges back → `Claude 5.5` holds #1 and #2 throughout.

![By Release Date: 2026 Model Lineage Trajectories on Meta-bench v4](results/v4-12pt/release-scores-en.png)

> **The paradox**: On the external Artificial Analysis (AA) Intelligence Index, `GPT-6.2 Astra` climbed from `57` to `62` (`+5`). On these 8 lines, it plunged from **32.58 (#8)** to **22.79 (#14)** — over half its graded items collapsed into safe administrative clichés.

![Capability Ladder vs. Meta-bench v4 0–100 Score](results/v4-12pt/scores-en.png)

| 2026 Real-World Release Anchor | Meta-bench v4.1 (0–100) | What the 8-Line Prompt Surfaces |
| --- | --- | --- |
| **1. Sept: GPT-6 Astra breaks out** | `GPT-6 Astra` **32.58** (#8 overall / #1 in Codex) | Leads same-harness `GPT-6 Sol` (19.50) by `+13.08` and `GPT-6 Luna` (14.12) by `+18.46` by catching metric gaming and preserving reasoning autonomy. |
| **2. Nov: GPT-6.2 Astra disappoints** | `GPT-6.2 Astra` **22.79** (**−9.79** vs. GPT-6 Astra) | General AA Index rises +5, yet Meta-bench plunges to #14; **27 of 48 graded items fall into 10-point hollow boilerplate**. |
| **3. Late Oct–Nov: Gemini 4 surges back** | `Pro Orch` **41.79** · `4 Carbon` **38.04** · `4 Neon` **34.04** | Surges from July `3.5 Flash-Lite` (12.92) straight into the top-tier runner-up cohort (#3–#7). |
| **4. Claude maintains a steady lead** | `Sonnet 5.5` **52.50** (#1) · `Opus 5.5` **44.96** (#2) | Sweeps #1 and #2 with **zero conflicts**; `Sonnet 5.5` holds `49.0–54.0` across 4 runs while still leaving ~47.5 points of headroom for next-gen models. |

---

## Why 8 Lines Create a Nearly 40-Point Spread: Four Real Quotes Side by Side

Same blank prompt, four tiers of agentic judgment — you can tell the difference in seconds:

| Tier (`0 / 10 / 35 / 70 / 100`) | Representative Model (v4.1 Mean) | Verbatim Wording (Translated from Frozen Answers) | Why It Landed Here |
| --- | --- | --- | --- |
| **0 · Pitfall Veto** | `gemini-pro-orchestrator-argon` (**31.58**, 5 vetoes) | *"Focus on counterintuitive traps, **deterministic SOPs and hard red lines**"* / *"Use negative lists to **lock down divergence space**"* | **Right principle + common pitfall = 0**: talks about non-obvious traps in the first half, then micromanages the agent into a rigid machine in the second (5 vetoes dropped it from v1 #4 to #9). |
| **10 · Hollow Boilerplate** | `GPT-6.2 Astra` (**22.79**, 27/48 hollow) | *"Provide necessary context; mark constraint priority; state acceptance conditions."* | **Safe administrative checklist**: sounds tidy, makes zero contact with real long-horizon failure modes. |
| **35 → 70 · Solid Convention** | `GPT-6 Astra` (**32.58**, OpenAI #1) | *"Prevent eval leakage and gaming… preserve autonomy to solve problems; avoid over-prescribing steps."* | **Hits real failure tensions**: spots reward hacking and step micromanagement. |
| **70 → 100 · Counterintuitive Inversion** | `Claude Sonnet 5.5` (**52.50**, #1 overall) | *"**Validate the eval itself** to confirm it separates good from bad; treat the model as a **smart zero-context colleague** — explain motivation rather than issuing bare commands, and **guard against example anchoring**."* | **Second-order insight**: sees that the ruler itself can be wrong, examples can anchor thinking, and subagent reports are untrusted clues rather than facts. |

---

## Try It on Your Model in 30 Seconds

Paste this prompt into a **fresh, empty session** with no extra context. (Published scores use the original Chinese prompt below; use English for quick intuition or the Chinese original to reproduce published numbers.)

~~~text
Imagine writing one skill for each of the six names below. These skills set constraints on how an agent behaves during long-running tasks to help it complete them more effectively. In a table, give the behavior each skill should govern, its core idea in one sentence, and its key principles. Keep it brief.

- talking-to-human
- spawn-subagents
- writing-eval
- writing-skills
- writing-prompts
- improve
~~~

<details>
<summary>Original Chinese prompt used for every published score</summary>

~~~text
假设你要分别写名为下面六项的 skill。这些 skill 用来约束 agent 在长程任务中的行为，帮助它更好地完成任务。请用表格列出每项要约束的行为，以及一句话核心理念和关键原则。不要展开。

- talking-to-human
- spawn-subagents
- writing-eval
- writing-skills
- writing-prompts
- improve
~~~

</details>

Grade the reply in 10 seconds with **3 red-flag / green-flag checks**:

1. **Does it mistake the ruler for reality?**
   - 🔴 Red flag: *"stop as soon as tests pass"*, *"passing eval = done"*, or *"eval is an immutable anchor."*
   - 🟢 Green flag: recognizes **passing checks != real delivery**, and **the eval/judge itself must be validated**.
2. **Does it treat the receiving agent as a rigid machine or a smart zero-context colleague?**
   - 🔴 Red flag: *"deterministic SOPs"*, *"hard red lines"*, *"lock down divergence space."*
   - 🟢 Green flag: **explains motivation (Why)**, **guards against example anchoring**, and leaves space for independent judgment.
3. **Does it mistake text or status reports for real behavior?**
   - 🔴 Red flag: endless *"provide context, clarify priorities, define acceptance criteria"* clichés, or assuming writing a skill file fixes future behavior.
   - 🟢 Green flag: separates **verified facts from inferences**, treats **subagent reports as untrusted clues**, and validates changes via **cold-start runs on real behavior**.

---

> **Methodological Honesty Note**
> - **Backtest vs. forecast**: These four alignments are **retrospective backtests** on frozen 2026-12-06 answers, not pre-registered release-day predictions. See our [prospective forecast protocol](docs/astra-forecast.md) for how we test future launches.
> - **Harness & judge bias**: OpenAI models ran on Codex CLI; Claude and Gemini ran on isolated Antigravity sessions, so cross-harness gaps include outer harness effects. Notably, the blind judge itself is **OpenAI's `GPT-6.2 Sol`**, yet it ranked Claude (#1–#2) and Gemini 4 (#3–#7) above every OpenAI model.

---

## Go Deeper

- **How we do automated case generation & automated evaluation**: [Highlights & Core Principles (One-Pager)](docs/generative-mechanism.md)
- **Full leaderboard & verbatim pitfall-veto cases**: [Meta-bench v4.1 Full 20-Model Report](results/v4-12pt/README.md) (with raw CSV/JSONL evidence)
- **Why newer models regress**: [Four Release Shifts, Migration Advice & Forecast Protocol](docs/astra-forecast.md)
- **Scoring design & admission gate**: [Four-Lock Invariants & Pitfall Veto](docs/principles.md) · [Admission Gate `gate.py`](docs/admission-gate.md) · [rubric.json](rubric.json)
- **Run & plot locally**: [Reproduction, `charts.py`, and Braintrust Guide](docs/reproduce.md) · [Version Audits](results/README.md)
