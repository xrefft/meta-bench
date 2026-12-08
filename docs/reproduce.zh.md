# 复现指南（本地 CLI 与 Braintrust 对比）

[English](reproduce.md) · [返回首页](../README.zh.md)

Meta-bench 的运行器 [`bench.py`](../bench.py) 只依赖 Python 标准库。它把唯一公开题面 [`prompt.txt`](../prompt.txt) 发给被测模型命令一次，再把模型回答和隐藏标准 [`rubric.json`](../rubric.json)（含 `matching_policy`）交给独立裁判命令评分。

---

## 一、本地命令行运行

在仓库根目录执行：

~~~bash
# 1. 查看被测模型唯一可见的题面
python bench.py prompt

# 2. 调用任意被测模型命令，生成回答 JSON
python bench.py run answer.json -- YOUR_CANDIDATE_COMMAND

# 3. （可选）导出发给裁判的完整盲评数据包
python bench.py judge-packet answer.json --output judge_packet.json

# 4. 调用裁判命令打分（程序自动校验 14 个评分点 ID 与原文逐字引证）
python bench.py grade answer.json grades.json -- YOUR_JUDGE_COMMAND

# 5. 输出百分制总分与逐项明细（内部 JSON 仍保留原始分值）
python bench.py report grades.json
~~~

**被测隔离要求**：每次运行被测模型时，应在**空目录、无仓库上下文的全新会话**中只输入 `prompt.txt`，确保模型看不到 `rubric.json` 或历史报告。

若修改了 [`prompt.txt`](../prompt.txt)，可重新导出 Braintrust 数据集：

~~~bash
python bench.py braintrust-dataset --output integrations/braintrust/dataset.json
~~~

---

## 二、在 Braintrust Playground 上对比多模型（以 GPT-6.2 Astra 与 Claude Fable 5.2 为例）

[Braintrust Playground](https://docs.braintrust.dev/evaluate/playgrounds) 支持把同一道题同时发给多个模型并挂接统一裁判：

1. **导入数据集**：在 Playground 导入只有一行的 [`integrations/braintrust/dataset.json`](../integrations/braintrust/dataset.json)，两个模型任务的用户消息均设为 `{{input}}`。
2. **配置被测模型**：例如填入 `gpt-6.2-astra`（见 [OpenAI 模型页](https://developers.openai.com/api/docs/models/gpt-6.2-astra)）与 `claude-fable-5-2`（见 [Anthropic 模型页](https://platform.claude.com/docs/en/models/fable-5-2/overview)），并记录各自推理强度（如 `medium`）。
3. **推送评分器**：[`integrations/braintrust/scorers.py`](../integrations/braintrust/scorers.py) 会自动读取根目录 [`rubric.json`](../rubric.json) 生成逐点 LLM 裁判（默认裁判模型 `gpt-6.2-sol`，可通过环境变量 `META_BENCH_JUDGE_MODEL` 覆盖）：

   ~~~bash
   bt functions push integrations/braintrust/scorers.py
   ~~~

4. **汇总为百分制**：将全部评分器挂到各模型任务上。各评分点内部仍按 `1 / 0.5 / 0.3 / 0.3 / 0` 打分；在报告中取 `各点得分算术平均 × 100`（等价于 `总分 / 点数 × 100`）即可得到统一的百分制分数。分差较小时，请直接核查原始回答与裁判引证理由。

### 模型网关与额度说明

- Braintrust 内置免费列表通常不直接覆盖上述两款前沿模型，可在后台连接 [OpenAI 与 Anthropic 官方 Provider](https://docs.braintrust.dev/admin/ai-providers)，或通过单一付费网关调用：
  - **[Vercel AI Gateway](https://vercel.com/docs/ai-gateway/sdks-and-apis)**：在 Braintrust 添加 [OpenAI 格式自定义 Provider](https://docs.braintrust.dev/integrations/ai-providers/custom)，Base URL 填 `https://ai-gateway.vercel.sh/v1`，登记 `openai/gpt-6.2-astra`、`anthropic/claude-fable-5.2`（若裁判也走网关，推送前设 `META_BENCH_JUDGE_MODEL=openai/gpt-6.2-sol`）。
  - **[OpenRouter](https://openrouter.ai/models)**：同样支持单 Key 调用多厂商付费模型。
- 截至 2026-12-06，普通注册免费额度（如 [Vercel 每月 \$5 免费层](https://vercel.com/ai-gateway/models?freeTier=true) 或 [OpenRouter 免费模型](https://openrouter.ai/pricing/)）均不包含这两款前沿付费模型；符合条件的 [ChatGPT Pro/Business](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions) 或 [Claude Max/Ultra/Team](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) 订阅可按各自平台规则申领 API 额度。
- **其他外部平台备注**：[Kaggle Community Benchmarks](https://www.kaggle.com/docs/benchmarks) 当前目录不含 OpenAI 模型；[Artificial Analysis Optima](https://artificialanalysis.ai/optima) 公开说明的单项判分为二值制，尚未验证能否直接承载本项目的五档计分。
