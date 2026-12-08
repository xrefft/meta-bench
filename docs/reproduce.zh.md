# 复现指南、出图机制与报告规范

[English](reproduce.md) · [返回首页](../README.zh.md)

Meta-bench 的核心运行器 [`bench.py`](../bench.py) 与矢量出图器 [`charts.py`](../charts.py) 均遵循**标准库优先、数据与展示解耦**的原则：内部存储保持加权原始分值（v4 为 `0 / 0.10 / 0.35 / 0.70 / 1.00`，S 级 `1.5` / A 级 `1.0`），报告与图表统一折算为**百分制（`0–100`，空话基准 `10.0` / 常规原则 `35.0`）**。

---

## 一、报告必含双图规范与出图机制（`charts.py` + `models.json`）

### 1. 为什么每份报告必须同时包含这两张对比图？

任何一次多模型评测报告，**必须同时生成并嵌入以下两张核心对比图**（缺一不可，由 `charts.py --verify-md` 做自动门禁校验）：

1. **跑分天梯对比图（`scores-zh.png` / `scores-en.png`）**：
   - 横轴按外部通用能力跑分天梯（[Artificial Analysis Intelligence Index](https://artificialanalysis.ai/models)，max 推理强度）从低到高排列，无公开指数的编排端点置于右侧分隔线之后；纵轴展示四轮单次散点、算术平均横杠及 `10.0` 空话基准线 / `35.0` 常规原则线。
   - **不可替代的作用**：直接检验“通用刷题/推理天梯爬升，是否自动转化为开放长程 Agent 元认知能力”。
2. **by 推出时间的对比图（`release-scores-zh.png` / `release-scores-en.png`）**：
   - 横轴按模型首次宣布发布日期等比例映射真实天数，同色折线串联同一产品线（如 `Astra`、`Sol`、`Terra`、`Luna`、`Gemini 3.x / 4`、`Claude 5.5`）的版本演化；当跨不同 Agent 框架对比时，自动采用共享时间轴的上下双面板隔离框架效应。
   - **不可替代的作用**：直接检验“同一实验室随着时间迭代，新版本是在进化，还是因为追求封闭任务强收敛而在开放长程哲学上倒退”。

*(可选第三张辅助诊断图：`--heatmap` 生成 `point-heatmap-{zh,en}.png` 十二点辩证倒错与冲突热点矩阵。)*

### 2. 双层出图机制（彻底告别 `matplotlib` 缺失与中文字体乱码）

- **元数据注册表 [`models.json`](../models.json)**：集中登记所有被测模型的厂商、运行框架（Harness）、产品线（Lineage）、AA 指数与首次发布日期。新增被测模型只需在 `models.json` 补一条记录，无需改绘图代码。
- **第一层：零外部依赖纯标准库 SVG 引擎**：`charts.py` 直接由原始 `responses.jsonl` 与 `rubric.json` 计算百分制分值，使用确定性包围盒与线段避让算法排版标签（同日多模型发布也不重叠），生成原生支持中日韩字体的高清矢量 SVG。
- **第二层：`@2x` Retina PNG 自动光栅化（双后端降级）**：
  1. 优先调用 **Playwright Headless Chromium**（等待 `document.fonts.ready` 后按 `device_scale_factor=2` 精确裁切为超清 PNG，适配微信公众号、小红书、X/Twitter 与 GitHub 传播）；
  2. 若环境未装 `playwright` 库，自动降级调用系统自带的 **Edge / Chrome 无头命令行**（`--headless --force-device-scale-factor=2`）直出 PNG；也可加 `--keep-svg` 同时保留矢量源文件。

~~~bash
# 从一份或多份 responses.jsonl 一键生成必选双图 + 热点矩阵，并校验报告 Markdown 是否嵌入双图
python charts.py results/v4-12pt/responses.jsonl \
  --out-dir results/v4-12pt \
  --heatmap \
  --verify-md README.zh.md README.md results/v4-12pt/README.zh.md results/v4-12pt/README.md
~~~

---

## 二、本地命令行运行评测（`bench.py`）

在仓库根目录执行：

~~~bash
# 1. 查看被测模型唯一可见的题面
python bench.py prompt

# 2. 在空白隔离上下文中调用被测模型命令，生成回答 JSON
python bench.py run answer.json -- YOUR_CANDIDATE_COMMAND

# 3. （可选）导出发给裁判的完整盲评数据包
python bench.py judge-packet answer.json --output judge_packet.json

# 4. 调用裁判命令打分（程序自动校验 12 个评分点 ID 与原文逐字引证）
python bench.py grade answer.json grades.json -- YOUR_JUDGE_COMMAND

# 5. 输出百分制总分与逐项明细（内部 JSON 仍保留原始分值）
python bench.py report grades.json
~~~

若修改了 [`prompt.txt`](../prompt.txt)，重新导出 Braintrust 数据集：

~~~bash
python bench.py braintrust-dataset --output integrations/braintrust/dataset.json
~~~

---

## 三、在 Braintrust Playground 上对比多模型

1. **导入数据集**：上传 [`integrations/braintrust/dataset.json`](../integrations/braintrust/dataset.json)，各模型任务用户消息填 `{{input}}`。
2. **配置模型**：例如 `gpt-6.2-astra`（[OpenAI 文档](https://developers.openai.com/api/docs/models/gpt-6.2-astra)）与 `claude-fable-5-2`（[Anthropic 文档](https://platform.claude.com/docs/en/models/fable-5-2/overview)），记录推理强度。
3. **推送评分器**：[`integrations/braintrust/scorers.py`](../integrations/braintrust/scorers.py) 自动读取根目录 [`rubric.json`](../rubric.json) 生成 12 个逐点裁判（默认裁判 `gpt-6.2-sol`，可用 `META_BENCH_JUDGE_MODEL` 覆盖）：

   ~~~bash
   bt functions push integrations/braintrust/scorers.py
   ~~~

4. **汇总为百分制**：内部各点按 `1.0 / 0.7 / 0.35 / 0.1 / 0.0` 乘以对应权重（S 级 `1.5`、A 级 `1.0`，加权满分 `15.0`）计分；报告中折算为 `加权总分 / 15.0 × 100` 即为百分制总分，随后用 `charts.py` 产出必含双图。

### 网关与平台备注

- 可直接连接 [Braintrust 官方 Provider](https://docs.braintrust.dev/admin/ai-providers)，或走 [Vercel AI Gateway](https://vercel.com/docs/ai-gateway/sdks-and-apis)（自定义 OpenAI 兼容端点 `https://ai-gateway.vercel.sh/v1`）及 [OpenRouter](https://openrouter.ai/models)。免费层（如 [Vercel 每月 \$5 免费额度](https://vercel.com/ai-gateway/models?freeTier=true)）通常不含前沿付费模型；[ChatGPT Pro/Business](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions) 或 [Claude Max/Ultra/Team](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) 可按平台规则申领 API 额度。
- [Kaggle Community Benchmarks](https://www.kaggle.com/docs/benchmarks) 当前未收录 OpenAI 模型；[Artificial Analysis Optima](https://artificialanalysis.ai/optima) 公开单项判分为二值制。
