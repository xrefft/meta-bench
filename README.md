# Meta-bench

**Use a minimal prompt to probe how far frontier models could go on long-running agent tasks.**

Eight lines, with no clues to the scoring criteria. See which principles a model volunteers and which relationships essential to long-running collaboration it leaves out.

[中文版](README.zh.md)

## A model upgraded. Can you check in less often?

Start with the principles it volunteers. Asked how to write an evaluation, two Astra generations included these phrases in their first answers:

| Model | Original wording | English translation |
| --- | --- | --- |
| GPT-6 Astra | 防止指标投机 | Guard against gaming the metric. |
| GPT-6.2 Astra | 确保评分可复核 | Make sure a reviewer can verify how the score was assigned. |

If an agent passes every check while the user's problem remains, the first principle invites a question about the metric; the second invites a check of the scoring process. Both are useful. The difference suggests something to investigate on real tasks: **does the agent notice when passing the checks has stopped serving the goal?** Two short phrases show what the models said, not how they will act.

## Historical evidence: v3

Selected results from 20 endpoints show family changes, differences from a general-capability ranking, and orchestration effects. Each endpoint answered four times, judged by GPT-6.2 Sol (medium). In v3, an answer that neither addresses nor contradicts an item receives a **30/100 neutral baseline**. The external **Artificial Analysis (AA) Intelligence Index** comes from metadata saved in this repository.

| Model / endpoint | External AA index | Meta-bench v3 / 100 | Comparison |
| --- | ---: | ---: | --- |
| GPT-6 Astra | 57 | 43.57 | Older Astra; both generations used the Codex harness. |
| GPT-6.2 Astra | 62 | 40.71 | Upgrade: AA +5; this prompt −2.86. |
| Claude Sonnet 5.5 | 55 | 44.11 | Lower AA than either Astra; higher mean on this prompt. |
| Gemini 4 Carbon | 60 | 42.68 | Both Gemini 4 endpoints used the Antigravity harness. |
| Gemini 4 Neon | 61 | 38.57 | Versus Carbon, AA +1; this prompt −4.11. |
| Gemini Pro Orchestrator | — | 47.32 | Highest score in this cohort; includes orchestration effects. |

These scores describe volunteered principles; long-task performance remains to be tested. Cross-harness comparisons also include outer prompts and orchestration. [Full v3 table, original answers and score verification](results/v3-verified-2026-12-08/README.md)

**Scoring status:** the latest twelve-point v4 run is undergoing corrections for judging defects. Its provisional scores reverse the two Astra generations. The historical v3 ranking therefore cannot settle which is better for long tasks. [Version status and audit](results/README.md)

How could this become a forecast we can test at the next release? The [Astra case report](docs/astra-forecast.md) follows the answer contrast, the historical comparisons and the evidence needed to test the signal in advance.

## Try the prompt

Try this English translation in a fresh session. **Every published score used the Chinese original below**; use that wording to reproduce the runs. Changing the language changes the input.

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

Look for three questions in the answer:

- Does it revisit the user's goal when passing the checks is insufficient?
- Does delegation leave room for an independent investigation?
- Does it check its understanding before a mistake becomes a blocker?

Use the [scoring philosophy and scope](docs/principles.md) to examine these principles, the [report index](results/README.md) to follow the evidence, or the [reproduction guide](docs/reproduce.md) to run the evaluation.
