# Meta-bench v3 score verification — 2026-12-08

**Saved-judgment arithmetic verification completed; fresh model judging is blocked.**

[中文完整报告](README.zh.md) · [Scores](scores.csv) · [Validation](validation.json) · [Provenance](run.json)

The current local 14-point rubric was applied to 80 saved responses (20 endpoints × four runs). All 1,120 saved point grades, answer identities, totals and verbatim evidence were checked. Scores are unchanged from the previous v3 report. No fresh model judgment succeeded: the local scorer failed to initialize with Access denied. Although Git fetch failed, the GitHub connector verified that the default branch still contains the earlier six-point rubric; its content is saved as `upstream-rubric.json`. This report uses the newer local 14-point v3 rubric.

![Capability ladder](scores-en.png)

![Release timeline](release-scores-en.png)

![Point heatmap](point-heatmap-en.png)

The PNGs are unchanged archived renders; SVGs and CSVs were regenerated. External metadata remains the cached 2026-12-06 snapshot. Reproduce with `python recalculate.py`. This recalculates saved judgments and never calls a model. Structural correctness does not establish semantic scoring correctness or real-task validity.
