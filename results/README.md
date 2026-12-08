# Evaluation reports

[中文版](README.zh.md) · [Back to Meta-bench](../README.md)

The homepage comparison uses historical v3 scores. The latest v4 run changes the rubric and contains identified judging defects. Its provisional rankings require correction and verification.

| Version | What you can examine | Status |
| --- | --- | --- |
| [v4 twelve-point rejudgment](v4-12pt/README.zh.md) · [audit](v4-12pt/audit.zh.md) | New judgments of the same 80 saved answers, with six skills weighted equally. The provisional Astra order reverses v3. | All 80 answers judged. The audit found boundary-handling defects and inconsistent high scores. Rankings await corrected judging. Detailed report and audit are currently in Chinese. |
| [v3 score verification](v3-verified-2026-12-08/README.md) | All 80 answers, 1,120 item scores, verbatim evidence and recomputed totals. | Arithmetic and quotation checks completed. Existing semantic judgments reused. |
| [v3 original cohort](v3-2026-12-08/README.md) | Twenty endpoints, four answers each, scored on fourteen items. | Historical results behind the homepage comparisons. |
| [v1 OpenAI archive](openai-2026-12-06/README.md) | Earlier OpenAI runs with six scoring items. | Historical archive with a different rubric. |

A score-verification pass checks the saved judgments and their arithmetic. Rejudging changes the semantic assessments. Keep the rubric and harness attached to any result you quote.

[Fresh v3 judging startup diagnosis](v3-rejudge-2026-12-08/startup-diagnosis.md) records an earlier blocked attempt and its frozen-input runner.
