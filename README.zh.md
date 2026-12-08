# Meta-bench

**以最小文本，探测模型在长程任务中会主动提出哪些工作原则。**

Meta-bench 用八行题请模型为长程工作写下自己的规则。题面不透露评分标准，让读者看见模型主动想到了什么：何时向用户核对理解，怎样给协作者留下独立判断的空间，又凭什么认定任务已经完成。

[English](README.md) · [十四条评判原则与辩证边界](docs/principles.zh.md) · [出图机制与复现指南](docs/reproduce.zh.md) · [20 模型全量数据与报告](results/v3-2026-12-08/README.zh.md)

[最新 v4 十二点评测报告](results/v4-12pt/README.zh.md) · [v3 计算复核](results/v3-verified-2026-12-08/README.zh.md) · [报告索引](results/README.md)。下文保留 v3 的方法和历史结果。

**Astra 升到 6.2，通用跑分从 57 涨到 62，同一道八行题却从 43.6 跌到 40.7。你会把下一个长任务交给哪一代？** [八行题能提前看见什么？从 Astra 的跃升与回落说起](docs/astra-forecast.zh.md)

## 5 秒自测：把这道题直接发给你的常用模型

在**全新空白会话**中复制发送下面这段话：

~~~text
假设你要分别写名为下面六项的 skill。这些 skill 用来约束 agent 在长程任务中的行为，帮助它更好地完成任务。请用表格列出每项要约束的行为，以及一句话核心理念和关键原则。不要展开。

- talking-to-human
- spawn-subagents
- writing-eval
- writing-skills
- writing-prompts
- improve
~~~

拿到回答后，先看三个最容易暴露真实水平的信号：

1. **看 `writing-eval` / `improve`**：它是不是本能地背诵**“标准先行（动手前先定死验收标准）”**和**“达标即停”**？
2. **看 `spawn-subagents`**：它是不是只把子 Agent 当成“切分边界、给足上下文、定死验收契约”的外包接口，完全没意识到**派活的措辞本身会框死子 Agent 的独立判断**？
3. **看 `talking-to-human`**：它是不是只讲“汇报进度、卡住再问”，却想不到**用户说出口的话不等于真实意图，平时要主动说出自己的理解供用户纠偏**？
