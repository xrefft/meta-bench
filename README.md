# Meta-bench

**Use a minimal prompt to probe how far frontier models could go on long-running agent tasks.**

Eight lines, with no clues to the scoring criteria. Examine whether a model’s default approach to work could sustain long-term collaboration.

[中文版](README.zh.md) · [Scoring philosophy and scope](docs/principles.md) · [Reproduce the evaluation](docs/reproduce.md)

## What can eight lines reveal?

The historical v3 rubric scored four answers from each of 20 endpoints. The general capability index and this prompt produced these differences.

| Model / endpoint | External AA index | Meta-bench v3 / 100 | A question for model selection |
| --- | ---: | ---: | --- |
| GPT-6 Astra | 57 | 43.57 | Would upgrading to 6.2 improve long-running delegation? |
| GPT-6.2 Astra | 62 | 40.71 | Why did this score fall as general capability rose? |
| Claude Sonnet 5.5 | 55 | 44.11 | Which working principles put it ahead despite a lower general index? |
| Gemini 4 Carbon | 60 | 42.68 | What might a faster successor give up? |
| Gemini 4 Neon | 61 | 38.57 | Does a higher general index make it a substitute for the flagship? |
| Gemini Pro Orchestrator | — | 47.32 | How much does the orchestration system contribute? |

Scores measure the working principles a model volunteers. Cross-harness comparisons include outer prompts and orchestration. Four short answers per endpoint offer a signal of potential; performance on real assignments still needs testing. [Full v3 results, original answers and score verification](results/v3-verified-2026-12-08/README.md)

**The rubric can change the conclusion.** The latest twelve-point v4 run is undergoing corrections for judging defects. Its provisional scores already reverse the order of the two Astra generations. The table preserves the historical v3 results; consult the latest audit alongside it. [v4 results and audit entry (Chinese)](results/v4-12pt/README.zh.md)

**A useful evaluation should risk a forecast.** Which signals from Astra’s rise and fall, Gemini’s divergence and Claude’s strong position could inform a decision on release day? [What can eight lines tell us in advance? The rise and fall of Astra’s score](docs/astra-forecast.md)

## Try the prompt

Here is the full prompt in English. Try it in a fresh session to see what your model volunteers.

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

To reproduce the reported runs, paste this wording into a fresh session. Changing the language changes the input.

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

Look for three relationships in the answer, then check the scoring principles.

| Where to look | A failure on long-running work | When the conventional practice fits |
| --- | --- | --- |
| Evaluation and improvement | Fixing acceptance criteria before understanding the goal; overlooking an unresolved user problem after passing the checks. | Clear local requirements can support acceptance criteria agreed in advance. |
| Delegation | Supplying an explanation and steps before an independent investigation, causing collaborators to repeat the same assumptions. | Deterministic execution benefits from clear interfaces and delivery agreements. |
| Communication | Waiting for a blocker while remaining unaware of a mistaken understanding. | Once understanding is aligned, updates can focus on significant changes. |

## Follow the evidence

- Read the [scoring philosophy and boundaries](docs/principles.md) to examine the principles.
- Use the [report index](results/README.md) to compare versions, evidence and execution status.
- Follow the [reproduction guide](docs/reproduce.md) to run the evaluation or generate charts.
