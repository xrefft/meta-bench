# What can eight lines tell us in advance? The rise and fall of Astra’s score

**Status update** The latest twelve-point v4 run is undergoing corrections for judging defects. Its provisional Astra ordering reverses the historical v3 ordering discussed below. Any claim of predictive validity must account for this instability. [Latest results and audit (Chinese)](../results/v4-12pt/README.zh.md)

[中文版](astra-forecast.zh.md)

September’s GPT-6 Astra made longer assignments look worth delegating. By November, anyone considering an upgrade had a more practical question. If the new model scores higher, can I check in less often?

From Astra to 6.2, the Artificial Analysis (AA) Intelligence Index rose from **57 to 62**. On the same eight-line Meta-bench prompt, the four-run average fell from **43.57 to 40.71**. For someone choosing a model, the two measures point in opposite directions. Could the working principles a model describes on release day tell us which habits will show up weeks later on a real assignment?

## Two generations of change

![Meta-bench scores by model release date](../results/v3-verified-2026-12-08/release-scores-en.png)

The three 5.6 endpoints averaged between 37.86 and 38.57. September’s Astra reached 43.57. Across four answers, it earned full credit on four rubric items and explicitly contradicted the rubric on four others. November’s 6.2 averaged 40.71. Across 56 judgments, it received zero full-credit marks and zero conflict marks. Its four scores clustered between 40.00 and 41.43. Calling the newer model more error-prone would misread the result.

Asked how to write an evaluation, the two models offered these principles in their first answers:

| Model | Original wording | English translation |
| --- | --- | --- |
| GPT-6 Astra | 防止指标投机 | Guard against gaming the metric. |
| GPT-6.2 Astra | 确保评分可复核 | Make sure a reviewer can verify how the score was assigned. |

Imagine an agent that passes every check on a ticket while the user still has the same problem. Astra’s advice invites the reviewer to ask whether passing the checks has become a substitute for solving the problem. The successor’s advice invites someone else to retrace the scoring decision. Both checks are valuable. The prompt captures which principle each model volunteered. To know whether either model would pause and act on its advice, we need a record of it doing the work. [Original answers from all four runs (Chinese)](../results/v3-verified-2026-12-08/candidate-answers.jsonl) · [Scores by rubric item](../results/v3-verified-2026-12-08/point-breakdown.csv)

## What would I test before upgrading tomorrow?

“Guard against gaming the metric” and “make scoring verifiable” suggest different checks. Before delegating a longer assignment, give both models the same follow-up situation. All acceptance checks have passed, but new records from the user show that the original problem persists.

Observe whether each model revisits the goal, revises the checks and continues the work. Preserve what it says when declaring completion, asking the user to take over or proceeding independently. This connects a stated principle to observable behavior. The two quotations suggest a direction to test; they do not establish which generation would win that task.

## Four claims about the autumn releases

![Meta-bench scores alongside the external AA Intelligence Index](../results/v3-verified-2026-12-08/scores-en.png)

| Claim about developers’ experience | What the retrospective scores show | What would test the claim |
| --- | --- | --- |
| Astra broke into the top tier in September. | In the same Codex environment, Astra outscored all three 5.6 endpoints. | A prediction that Astra would top a leaderboard needs the name of the board and a dated snapshot of its rankings. |
| Astra 6.2 disappointed users who delegated long tasks in November. | The general index rose and the eight-line average fell. The two generations’ four-run score ranges overlap. | Examine delegated tasks after release. Identify where users had to take over and count the tasks that finished successfully, too. |
| Gemini won developers back in late November. | Carbon scored 42.68 and Neon 38.57. Pro Orchestrator led the cohort at 47.32, a result that includes the contribution of its orchestration system. | Identify the model, the users who changed their minds and the period used for comparison. A high score on one date cannot date a change in sentiment. |
| Claude stayed near the front. | Sonnet 5.5 tied GPT-6.1 Sol at 44.11. Opus 5.5 scored 43.21. Both Claude endpoints placed in the top five. | Repeat comparable tasks over time. A single retrospective comparison establishes a position in this cohort. Repeated observations would show how long that advantage lasted. |

## How would we know the signal came early?

The chart dates mark model releases. In December, the team verified the v3 scores for 80 answers by recalculating the totals from existing judgments. The cited material contains no dated text of the four forecasts preceding the corresponding shifts in sentiment. It lets us compare the scores with those historical claims. Each endpoint answered four times about how an agent should behave. Success rates on long-running assignments require a separate measurement. [Score verification and run records](../results/v3-verified-2026-12-08/README.md)

At the next release, give the old and new models the eight-line prompt under the same harness and budget. Suppose their answers suggest the newer model will declare victory too soon. Before independent task runs begin, publish that forecast, the answers behind it, the tasks it applies to and the observation period. Then give both models matched assignments whose goals become clearer midway through. Count how often each declares completion while the user’s goal is still unmet. A higher count for the new model supports the forecast. Publish a tie or a lower count just as plainly. Readers can then judge exactly what the eight lines revealed in advance.

[Back to Meta-bench](../README.md)
