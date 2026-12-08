# Meta-bench

**One zero-cue question to probe how frontier models actually think about long-horizon agent work.**

[中文版](README.zh.md) · [14 Principles & Dialectical Boundaries](docs/principles.md) · [Chart Engine & Reproduction Guide](docs/reproduce.md) · [20-Model Full Report & Data](results/v3-2026-12-08/README.md)

[Latest score verification (2026-12-08)](results/v3-verified-2026-12-08/README.md): saved v3 judgments recalculated; fresh judging is blocked. [Report index](results/README.md).

**From Astra to 6.2, the general benchmark rose from 57 to 62. On the same eight-line prompt, the score fell from 43.6 to 40.7. Which version would you trust with your next long task?** [Read the Astra report (Chinese)](docs/astra-forecast.zh.md)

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
