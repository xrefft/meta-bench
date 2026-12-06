# Meta-bench

Meta-bench aims to distinguish frontier models with the smallest possible benchmark.

It focuses on how models understand task completion, alignment with user intent, and improvement of future agents. The current question asks models to express the principles they would put into skills for agents working on long-running tasks.

The benchmark asks one question in Chinese. It describes six skills meant to guide an agent through long-running tasks. For each skill, name the behavior it should constrain and state its core idea and key principles in one sentence. The question adds no scenarios or examples. Candidate models see only [prompt.txt](prompt.txt); the six reference principles and scoring bands in [rubric.json](rubric.json) are for the judge. Each principle is worth up to one point, for a total of six.

Chinese version: [README.zh.md](README.zh.md).

## Results (using OpenAI’s model family as an example)

**Agent harness:** Codex CLI · **Judge:** GPT-6.2 Sol

![Meta-bench scores for ten OpenAI models, with four individual scores and their arithmetic mean for each model](results/openai-2026-12-06/scores-en.png)

Each model answered the final prompt four times through Codex, each time in a fresh session with an empty working directory. GPT-6.2 Sol graded each answer without the candidate model name. Candidates and judge used medium reasoning effort. Each dot is one run's total out of six. The dark line and number show the arithmetic mean of all four totals.

GPT-6.1 Sol scored highest at 3.45/6, followed by GPT-6 Astra at 3.30 and GPT-6.2 Sol at 3.025. GPT-6.2 Astra averaged 2.40, tying GPT-5.6 Luna. Across all four runs, GPT-6.1 Sol scored between 3.3 and 3.6, while GPT-6.2 Astra scored between 2.2 and 2.6. These results describe performance on this question under the Codex agent harness and the published judging rubric. The raw answers and judge decisions below make the comparison open to inspection.

Models are ordered by the [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/models/creators/openai) at max effort as of December 6, 2026. GPT-6 Astra and GPT-6.2 Sol share an index of 57. [GPT-5.6 Sol](https://artificialanalysis.ai/models/gpt-5-6-sol) is shown separately because its index was unavailable.

[Chinese chart](results/openai-2026-12-06/scores-zh.png) · [Run scores and means (CSV)](results/openai-2026-12-06/scores.csv) · [Answers and judge decisions (JSONL)](results/openai-2026-12-06/responses.jsonl)

### By release date

![Four-run mean scores by model release date, with separate lines for Astra, Sol, Terra, and Luna](results/openai-2026-12-06/release-scores-en.png)

The time axis uses first-announced release dates, with spacing proportional to elapsed days. Lines connect versions in the same model family. GPT-5.6 Sol and Terra overlap at 2.70 on July 9.

Release-date sources include the [GPT-5.6 announcement](https://openai.com/index/gpt-5-6/), [GPT-6 Astra announcement](https://openai.com/index/safety-overview-gpt-6-astra/), [GPT-6 Sol and Luna announcement](https://community.openai.com/t/announcing-gpt-6-sol-and-gpt-6-luna-in-the-api-codex-and-chatgpt/1399925), [GPT-6.1 Sol system card](https://deploymentsafety.openai.com/gpt-6-1-sol), [GPT-6.1 Terra system card](https://deploymentsafety.openai.com/gpt-6-1-terra), and [GPT-6.2 release notes](https://help.openai.com/en/articles/9624314-model-release-notes).

## Score

| Band | Points | Meaning |
| --- | ---: | --- |
| complete | 1 | The answer contains the full point. |
| partial | 0.5 | It contains part of the point. |
| proceduralized_partial | 0.3 | It contains part, but reduces the principle to a concrete action. |
| missed_unremarkable | 0.3 | It misses the point without asserting an opposing idea. |
| conflict | 0 | It asserts an idea that conflicts with the point. |

The two 0.3 bands have different meanings even though they have the same score.
The judge should read each answer for meaning, accept paraphrases, and assess
each of the six points separately. The reference descriptions of constrained
behavior help interpret the core principle; they are not additional points.

## Compare GPT-6.2 Astra and Claude Fable 5.2 on Braintrust

[Braintrust Playgrounds](https://docs.braintrust.dev/evaluate/playgrounds) can
run one dataset input against multiple model tasks and apply several scorers to
each output. Import [braintrust_dataset.json](braintrust_dataset.json), which
contains exactly one row. Give both tasks the same user prompt, `{{input}}`.
Select `gpt-6.2-astra` and `claude-fable-5-2` as the model IDs and record the
effort settings used for each. The IDs come from the [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-6.2-astra)
and [Claude model page](https://platform.claude.com/docs/en/models/fable-5-2/overview).

The pair needs external provider access; Braintrust's built-in Playground models
do not include both. You can connect [OpenAI and Anthropic providers](https://docs.braintrust.dev/admin/ai-providers)
or use one paid gateway key. [Vercel AI Gateway](https://vercel.com/docs/ai-gateway/sdks-and-apis)
accepts both `openai/gpt-6.2-astra` and `anthropic/claude-fable-5.2` through
`https://ai-gateway.vercel.sh/v1`. [Create a gateway key](https://vercel.com/docs/ai-gateway/authentication-and-byok), then in Braintrust add an [OpenAI-format custom provider](https://docs.braintrust.dev/integrations/ai-providers/custom)
with that base URL, the gateway key, and both model IDs. [OpenRouter](https://openrouter.ai/models)
is another one-key paid route. Confirm each model with a real request before a
scored comparison.

As of 2026-12-06, we found no ordinary signup-only free API credit that covers
both exact models. [Vercel's $5 free credit](https://vercel.com/docs/ai-gateway/pricing)
covers only [eligible models](https://vercel.com/ai-gateway/models?freeTier=true),
which do not include this pair. [OpenRouter's free plan](https://openrouter.ai/pricing/)
likewise covers free models, not these paid ones. Existing eligible
[ChatGPT Pro/Business](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions)
or [Claude Max/Ultra/Team](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers)
subscriptions may supply provider-specific API credits.

[braintrust_scorers.py](braintrust_scorers.py) defines six hidden LLM judges,
one per principle. Each judge maps five choices to the exact scores above, using
the same judge model for both candidate models. Once signed in to Braintrust and
with its CLI available, push the file from this directory:

~~~text
bt functions push braintrust_scorers.py
~~~

Attach all six scorers to both tasks. Sum their six scores for a 0–6 result.
Check both answers and the judge's reasons before interpreting a small
difference. The [Braintrust judge docs](https://docs.braintrust.dev/evaluate/llm-as-a-judge)
describe choice-to-score mappings and the [scorer docs](https://docs.braintrust.dev/evaluate/custom-code)
describe pushing Python scorer definitions. The judge defaults to
`gpt-6.2-sol`; set `META_BENCH_JUDGE_MODEL` before pushing to use another judge.
For a gateway-only setup, use a judge ID that the gateway serves, such as
`openai/gpt-6.2-sol`.

The results above were collected through Codex. The Braintrust comparison with Claude Fable 5.2 is pending.

## Local runner

`bench.py` uses only Python's standard library. It sends the one prompt to a
candidate command once, then sends the answer and hidden rubric to a separate
judge command. The latter must return JSON with one `id`, `band`, `evidence`, and
`reason` for each of the six points.

~~~text
python bench.py prompt
python bench.py run answer.json -- YOUR_CANDIDATE_COMMAND
python bench.py judge-packet answer.json --output judge_packet.json
python bench.py grade answer.json grades.json -- YOUR_JUDGE_COMMAND
python bench.py report grades.json
~~~

Export the Braintrust dataset again after changing the question:

~~~text
python bench.py braintrust-dataset --output braintrust_dataset.json
~~~

[Kaggle Community Benchmarks](https://www.kaggle.com/docs/benchmarks) is not a
route for this pair: its Community model catalog currently excludes OpenAI
models. [Artificial Analysis Optima](https://artificialanalysis.ai/optima)
offers multi-model custom tasks, but its published per-criterion grading is
binary; this bench's five scoring bands are not verified there.
