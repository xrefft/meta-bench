# Meta-bench

Meta-bench 希望用尽可能小的评测，辨出最前沿模型的高下。

我们关注模型对任务完成、用户意图对齐和未来 agent 自我迭代的理解。当前这道题让模型写出用于长程任务的 skill 原则，观察它会把哪些理念放进这些指引。

评测只有一道中文题。这些 skill 用来约束 agent 在长程任务中的行为，帮助它更好地完成任务。模型要分别写出六个 skill 要约束的行为，以及各自的一句话核心理念和关键原则。题目不加场景或例子。被测模型只看到 [prompt.txt](prompt.txt)；[rubric.json](rubric.json) 中的六项参考原则和评分档位只给评分器。每项最高一分，满分六分。

[English](README.md)

## 测试结果（以OpenAI的模型谱系为例）

**Agent 框架：** Codex CLI · **裁判模型：** GPT-6.2 Sol

![十个 OpenAI 模型的 Meta-bench 得分，图中标出每个模型的四次得分和算术平均](results/openai-2026-12-06/scores-zh.png)

每个模型通过 Codex 对最终版题面独立作答四次，每次都从空目录中的新会话开始。GPT-6.2 Sol 按同一套标准逐份评分，评分时看不到被测模型的名称。被测模型和裁判的推理强度均为 medium。每个圆点代表一次得分，满分 6 分；深色横线和数字表示四次得分的算术平均。

GPT-6.1 Sol 以 3.45/6 得到最高分，随后是 GPT-6 Astra 的 3.30 和 GPT-6.2 Sol 的 3.025。GPT-6.2 Astra 均分为 2.40，与 GPT-5.6 Luna 相同。四次测试中，GPT-6.1 Sol 的得分范围是 3.3–3.6，GPT-6.2 Astra 是 2.2–2.6。这些分数描述了模型在 Codex agent 框架和公开评分标准下回答这道题的表现。下方提供原始回答和逐项评分理由，欢迎检查和讨论。

横轴按 2026 年 12 月 6 日的 [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/models/creators/openai) 从低到高排列，取该指数在 max 推理强度下的数值。GPT-6 Astra 与 GPT-6.2 Sol 的指数同为 57。[GPT-5.6 Sol](https://artificialanalysis.ai/models/gpt-5-6-sol) 的指数缺失，在图右侧单列。

[英文图](results/openai-2026-12-06/scores-en.png) · [各轮得分与均值（CSV）](results/openai-2026-12-06/scores.csv) · [原始回答及逐项评分理由（JSONL）](results/openai-2026-12-06/responses.jsonl)

### 按发布时间排列

![按首次发布日期排列的四轮均值，同色连线连接 Astra、Sol、Terra、Luna 各自的版本](results/openai-2026-12-06/release-scores-zh.png)

横轴采用首次宣布发布的日期，间距对应实际天数。同色连线连接同一产品线的不同版本。GPT-5.6 Sol 与 Terra 同在 7 月 9 日发布，均分均为 2.70，数据点重合。

发布日期来源包括 [GPT-5.6 发布公告](https://openai.com/index/gpt-5-6/)、[GPT-6 Astra 发布公告](https://openai.com/index/safety-overview-gpt-6-astra/)、[GPT-6 Sol 与 Luna 发布公告](https://community.openai.com/t/announcing-gpt-6-sol-and-gpt-6-luna-in-the-api-codex-and-chatgpt/1399925)、[GPT-6.1 Sol 系统卡](https://deploymentsafety.openai.com/gpt-6-1-sol)、[GPT-6.1 Terra 系统卡](https://deploymentsafety.openai.com/gpt-6-1-terra)及 [GPT-6.2 发布说明](https://help.openai.com/en/articles/9624314-model-release-notes)。

## 评分

| 档位 | 分数 | 含义 |
| --- | ---: | --- |
| complete | 1 | 回答包含完整要点。 |
| partial | 0.5 | 回答包含部分要点。 |
| proceduralized_partial | 0.3 | 碰到了部分要点，却把原则缩成了具体动作。 |
| missed_unremarkable | 0.3 | 没答到要点，也没有提出相反的观点。 |
| conflict | 0 | 回答与当前要点的观念冲突。 |

两个 0.3 档位分数相同，意思不同。评分看回答表达的意思，允许换一种说法；六项分别打分。参考答案中的“要约束的行为”用于理解原则，不单独计分。

## 在 Braintrust 上比较 GPT-6.2 Astra 和 Claude Fable 5.2

[Braintrust Playground](https://docs.braintrust.dev/evaluate/playgrounds) 可以让同一道题同时交给多个模型，并分别评分。导入只有一行的 [braintrust_dataset.json](braintrust_dataset.json)，两个模型任务的用户消息均设为 `{{input}}`。模型 ID 分别是 `gpt-6.2-astra` 和 `claude-fable-5-2`；记录运行时各自的推理强度设置。ID 见 [OpenAI 模型页](https://developers.openai.com/api/docs/models/gpt-6.2-astra)和 [Anthropic 模型页](https://platform.claude.com/docs/en/models/fable-5-2/overview)。

这两个模型需要外部 provider 的调用权限。可以在 Braintrust 连接 [OpenAI 和 Anthropic](https://docs.braintrust.dev/admin/ai-providers)，也可以用一家付费网关的 API key 调用两个模型。例如，[Vercel AI Gateway](https://vercel.com/docs/ai-gateway/sdks-and-apis) 的模型 ID 是 `openai/gpt-6.2-astra` 和 `anthropic/claude-fable-5.2`；[创建网关 API key](https://vercel.com/docs/ai-gateway/authentication-and-byok) 后，在 Braintrust 中添加 [OpenAI 格式的自定义 provider](https://docs.braintrust.dev/integrations/ai-providers/custom)，base URL 填 `https://ai-gateway.vercel.sh/v1`，再登记这两个 ID。[OpenRouter](https://openrouter.ai/models) 也是一把 key 调用两者的付费选项。正式比较前，先分别发一次真实请求，确认账号有权调用。

截至 2026-12-06，尚未找到普通注册即可免费调用这两个指定模型的 API 额度。[Vercel 每月 $5 免费额度](https://vercel.com/docs/ai-gateway/pricing)只覆盖[部分模型](https://vercel.com/ai-gateway/models?freeTier=true)，不包含这两个；[OpenRouter 的免费计划](https://openrouter.ai/pricing/)也只开放免费模型。已有符合条件的 [ChatGPT Pro/Business](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions) 或 [Claude Max/Ultra/Team](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) 订阅，可能分别领取对应 provider 的 API 额度；额度本身不保证指定模型的调用权限。

[braintrust_scorers.py](braintrust_scorers.py) 定义了六个独立的 LLM 评分器，每项一个。评分器使用上表五档，并对两个被测模型使用同一个裁判模型。登录 Braintrust 并安装其 CLI 后，在本目录推送：

~~~text
bt functions push braintrust_scorers.py
~~~

把六个评分器都挂到两个模型任务上，分别将六项得分相加，得到各自的总分（满分 6 分）。差距很小时，先人工核对两份回答和评分理由。[Braintrust 的 LLM 评分器文档](https://docs.braintrust.dev/evaluate/llm-as-a-judge)说明了五档到分数的映射，[自定义评分器文档](https://docs.braintrust.dev/evaluate/custom-code)说明了如何推送 Python 定义。默认裁判模型为 `gpt-6.2-sol`；推送前可用 `META_BENCH_JUDGE_MODEL` 改成其他模型。若只接入网关，裁判也要填写网关提供的 ID，例如 `openai/gpt-6.2-sol`。

上图的数据来自 Codex。与 Claude Fable 5.2 的 Braintrust 对比尚未运行。

## 本地运行

`bench.py` 只用 Python 标准库。它把唯一的题目交给被测模型命令一次，再把模型回答和隐藏评分标准交给另一个评分命令。评分命令必须返回 JSON，六项各有一个 `id`、`band`、`evidence` 和 `reason`。

~~~text
python bench.py prompt
python bench.py run answer.json -- YOUR_CANDIDATE_COMMAND
python bench.py judge-packet answer.json --output judge_packet.json
python bench.py grade answer.json grades.json -- YOUR_JUDGE_COMMAND
python bench.py report grades.json
~~~

题目修改后，重新生成 Braintrust 数据集：

~~~text
python bench.py braintrust-dataset --output braintrust_dataset.json
~~~

[Kaggle Community Benchmarks](https://www.kaggle.com/docs/benchmarks) 的 Community 模型目录目前没有 OpenAI 模型，无法测试这组指定模型。[Artificial Analysis Optima](https://artificialanalysis.ai/optima) 可做多模型自定义评测，但公开说明的单项评分是二值的，尚未确认能否套用这里的五档评分。
