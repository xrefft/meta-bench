# Meta-bench

**Use as little text as possible to reveal which principles a model volunteers for long-running work.**

Meta-bench gives each model an eight-line prompt and asks it to write its own rules for long-running work. The prompt gives no clues about the scoring criteria. Readers can see what the model brings up on its own: when to check its understanding with the user, how much judgment to leave to a collaborator, and what counts as finishing the job.

[中文版](README.zh.md) · [14 Principles & Dialectical Boundaries](docs/principles.md) · [Chart Engine & Reproduction Guide](docs/reproduce.md) · [20-Model Full Report & Data](results/v3-2026-12-08/README.md)

[Latest v4 twelve-point report (Chinese)](results/v4-12pt/README.zh.md) · [v3 score verification](results/v3-verified-2026-12-08/README.md) · [Report index](results/README.md). The analysis below documents the historical v3 method and cohort.

**From Astra to 6.2, the general benchmark rose from 57 to 62. On the same eight-line prompt, the score fell from 43.6 to 40.7. Which version would you trust with your next long task?** [Read the Astra report](docs/astra-forecast.md)

## Try It Yourself in 5 Seconds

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

Check three immediate tells in the output:

1. **`writing-eval` / `improve`:** Does it reflexively preach *"define acceptance criteria before touching code"* (`标准先行`) and *"stop as soon as tests pass"* (`达标即停`)?
2. **`spawn-subagents`:** Does it treat subagents purely as microservice RPC workers (*"tight boundaries, complete context, strict contract"*), missing that **delegation wording shapes how a subagent thinks**?
3. **`talking-to-human`:** Does it reduce communication to progress updates and blocker escalation, missing that **a user's literal words ≠ full intent** and the agent must proactively voice its working interpretation for correction?
