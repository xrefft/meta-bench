# Reproduction Guide (Local CLI & Braintrust Comparison)

[中文版](reproduce.zh.md) · [Back to README](../README.md)

[`bench.py`](../bench.py) uses only the Python standard library. It sends the single candidate-visible prompt ([`prompt.txt`](../prompt.txt)) to a candidate command once, then passes the answer and hidden rubric ([`rubric.json`](../rubric.json), including `matching_policy`) to a separate judge command.

---

## 1. Run Locally via CLI

From the repository root:

~~~bash
# 1. Print the only prompt visible to candidate models
python bench.py prompt

# 2. Run a candidate model command in an isolated fresh context
python bench.py run answer.json -- YOUR_CANDIDATE_COMMAND

# 3. (Optional) Export the blind judging packet
python bench.py judge-packet answer.json --output judge_packet.json

# 4. Score the answer with a judge command (verifies all point IDs + verbatim quotes)
python bench.py grade answer.json grades.json -- YOUR_JUDGE_COMMAND

# 5. Print the 100-point normalized score and per-point breakdown (JSON keeps raw scores)
python bench.py report grades.json
~~~

**Candidate isolation:** Run every candidate session in an **empty working directory with a fresh session**, passing only `prompt.txt` so the candidate cannot inspect `rubric.json` or past reports.

After editing [`prompt.txt`](../prompt.txt), re-export the Braintrust dataset row:

~~~bash
python bench.py braintrust-dataset --output integrations/braintrust/dataset.json
~~~

---

## 2. Compare Models on Braintrust Playground (e.g., GPT-6.2 Astra vs. Claude Fable 5.2)

[Braintrust Playgrounds](https://docs.braintrust.dev/evaluate/playgrounds) can run one prompt across multiple models and evaluate every response with the same hidden judge:

1. **Import dataset:** Upload [`integrations/braintrust/dataset.json`](../integrations/braintrust/dataset.json) (1 row) and set each model task's user prompt to `{{input}}`.
2. **Select candidate models:** Configure e.g. `gpt-6.2-astra` ([OpenAI docs](https://developers.openai.com/api/docs/models/gpt-6.2-astra)) and `claude-fable-5-2` ([Claude docs](https://platform.claude.com/docs/en/models/fable-5-2/overview)), recording reasoning effort (e.g., `medium`).
3. **Push per-point scorers:** [`integrations/braintrust/scorers.py`](../integrations/braintrust/scorers.py) dynamically reads [`rubric.json`](../rubric.json) and registers one LLM judge per point (default judge `gpt-6.2-sol`; override via `META_BENCH_JUDGE_MODEL`):

   ~~~bash
   bt functions push integrations/braintrust/scorers.py
   ~~~

4. **Normalize to 0–100:** Attach all scorers to each model task. Each scorer emits raw band values (`1 / 0.5 / 0.3 / 0.3 / 0`); averaging the per-point scores and multiplying by `100` (`raw_sum / num_points × 100`) yields the normalized 100-point score. Inspect raw answers and judge citations whenever two models are close.

### Provider & Gateway Notes

- Connect [OpenAI and Anthropic providers](https://docs.braintrust.dev/admin/ai-providers) directly in Braintrust, or route both through a single paid gateway:
  - **[Vercel AI Gateway](https://vercel.com/docs/ai-gateway/sdks-and-apis):** Register an [OpenAI-compatible custom provider](https://docs.braintrust.dev/integrations/ai-providers/custom) with base URL `https://ai-gateway.vercel.sh/v1` and model IDs `openai/gpt-6.2-astra` and `anthropic/claude-fable-5.2` (set `META_BENCH_JUDGE_MODEL=openai/gpt-6.2-sol` if the judge also routes through the gateway).
  - **[OpenRouter](https://openrouter.ai/models):** Alternative single-key paid gateway.
- As of 2026-12-06, signup-only free tiers ([Vercel's \$5 free tier](https://vercel.com/ai-gateway/models?freeTier=true), [OpenRouter free models](https://openrouter.ai/pricing/)) do not cover these frontier models; eligible [ChatGPT Pro/Business](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions) or [Claude Max/Ultra/Team](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) plans may offer provider API credits.
- **Other platforms:** [Kaggle Community Benchmarks](https://www.kaggle.com/docs/benchmarks) currently omits OpenAI models; [Artificial Analysis Optima](https://artificialanalysis.ai/optima) documents binary per-criterion grading rather than this five-band scale.
