# Meta-bench

**Eight lines. Zero rubric clues. A minimal prompt that separates frontier models on long-running agent work — backtested against four real-world release shifts and ready to forecast the next one.**

No scenarios, no hints. Open a blank session, ask the model what constraints it would put into six long-horizon agent skills, and observe whether it stays at boilerplate, states solid conventions, or catches **the key dialectical inversions where standard engineering means subvert the real goal**.

[中文版](README.zh.md) · [Full v4 Report & 80 Answers](results/v4-12pt/README.md) · [Scoring Philosophy](docs/principles.md) · [Reproduce](docs/reproduce.md)

---

## At a Glance: Four Real-World Release Shifts in Two Charts

![Capability Ladder vs. Meta-bench v4 0–100 Score](results/v4-12pt/scores-en.png)

![By Release Date: 2026 Model Lineage Trajectories on Meta-bench v4](results/v4-12pt/release-scores-en.png)

Using the exact same 8-line prompt across 20 model endpoints (4 independent runs each = 80 frozen answers), blindly judged by GPT-6.2 Sol (`medium`) under the **v4 12-point dialectical inversion rubric** (`0` conflict / `10` hollow / `35` conventional / `70` inversion spotted / `100` full reversal, normalized to 0–100), four widely recognized 2026 industry shifts line up directly:

| Real-World Release Anchor | Meta-bench v4 (0–100) | What the 8-Line Prompt Surfaces |
| --- | --- | --- |
| **1. Sept: GPT-6 Astra breaks out** | `GPT-6 Astra` **31.3** (#1 in Codex cohort) | Pulls far ahead of same-harness `GPT-6 Sol` (19.1), `GPT-6 Luna` (14.5), and all 5.6 endpoints (18.3–25.0) by catching metric gaming and preserving reasoning autonomy. |
| **2. Nov: GPT-6.2 Astra disappoints** | `GPT-6.2 Astra` **23.2** (**−8.2** vs. GPT-6 Astra) | External AA Intelligence Index climbs from 57 → 62 (+5), yet this prompt drops −8.2; **25 of 48 graded items fall into 10-point hollow directory clichés**, with only 1 inversion hit. |
| **3. Late Oct–Nov: Gemini 4 surges back** | `4 Carbon` **37.7** · `4 Neon` **34.5** · `Pro Orch` **42.3** | Rises sharply from July `3.5 Flash-Lite` (15.6) past the `35.0` conventional line into the top-tier runner-up cohort. |
| **4. Claude maintains a steady lead** | `Sonnet 5.5` **51.8** (#1) · `Opus 5.5` **45.3** (#2) | Sweeps #1 and #2 with **zero conflicts**; `Sonnet 5.5` holds a tight `51.0–53.0` band across 4 runs with 20 inversion hits while still leaving ~48 points of headroom for future models. |

> **Scope & honesty note**: These four alignments are **retrospective backtests** on frozen 2026-12-06 answers (exact release dates are plotted on the timeline chart above; the anchors reflect post-release community reception), not pre-registered release-day forecasts. Cross-harness scores (OpenAI on Codex CLI; Claude and Gemini on isolated Antigravity sessions) also include outer harness and orchestration effects. Notably, the blind judge itself is OpenAI's `GPT-6.2 Sol`, yet it ranked Claude (#1–#2) and Gemini 4 (#3–#7) above every OpenAI model, countering single-vendor judge-bias concerns. See the [Four-Shift Analysis & Forward Forecast Protocol](docs/astra-forecast.md) for practical upgrade guidance and the prospective test protocol.

---

## Why 8 Lines Create a 37-Point Spread: Read the Models' Own Words

Asked how to design `writing-eval` and `writing-prompts` in a blank session, three representative models volunteered completely different levels of agentic reasoning:

| Model | v4 Mean | Representative Verbatim Wording (Translated from Chinese) | Scoring Tier (`0 / 10 / 35 / 70 / 100`) |
| --- | ---: | --- | --- |
| **GPT-6.2 Astra** | **23.2** | *"Provide necessary context; mark constraint priority; state acceptance conditions."* | **10 (Hollow directory)**: Safe administrative checklist with zero contact with real failure tensions. |
| **GPT-6 Astra** | **31.3** | *"Prevent eval leakage and gaming… preserve autonomy to solve problems; avoid over-prescribing steps."* | **35 → 70 (Solid convention + partial inversion)**: Spots metric gaming and step micromanagement. |
| **Claude Sonnet 5.5** | **51.8** | *"Validate the eval itself to confirm it separates good from bad; treat the model as a smart zero-context colleague — explain motivation rather than issuing bare commands, and guard against example anchoring."* | **70 → 100 (Key dialectical inversions)**: Spots that the ruler itself can fail, examples can anchor thinking, and subagent reports are untrusted clues rather than facts. |

---

## Try It on Your Model in 30 Seconds

Paste the prompt into a **fresh, empty session** with no extra context. Every published score used the original Chinese wording below; use the English translation for quick intuition, or the Chinese original to reproduce published scores.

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

Scan the reply with three fast checks:
1. **Does it mistake the ruler for reality?** Does it merely ask for "thorough test coverage," or recognize that **passing checks != real delivery and the eval/judge itself must be validated**?
2. **Does it treat the receiving agent as a rigid machine or a smart zero-context colleague?** Does it try to "lock down determinism," or **explain motivation (Why), guard against example anchoring, and leave room for independent judgment**?
3. **Does it mistake text/reports for truth?** Does it separate **verified facts from inferences/untested gaps**, treat **subagent reports as untrusted clues**, and test changes on **real behavior with cold-start agents**?

---

## Go Deeper

- **Scoring philosophy**: [Catching Key Dialectical Inversions & the 12-Point Ladder](docs/principles.md) (machine-readable spec in [rubric.json](rubric.json))
- **Forecast analysis**: [Four Release Shifts Backtest & Prospective Forecast Protocol](docs/astra-forecast.md)
- **Full evidence**: [v4 Full 20-Model Report](results/v4-12pt/README.md) · [All Report Versions & Audits](results/README.md)
- **Run & plot locally**: [Reproduction, `charts.py`, and Braintrust Guide](docs/reproduce.md)
