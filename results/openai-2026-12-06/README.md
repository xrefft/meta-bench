# OpenAI Model Family Baseline (2026-12-06 · Rubric v1)

- **Agent harness:** Codex CLI (fresh session, empty working directory per run)
- **Judge:** `gpt-6.2-sol` (`medium` reasoning effort, blind to candidate model identity)
- **Candidate reasoning effort:** `medium` (4 independent runs per model)
- **Rubric version:** `v1` (6 foundational points, raw `0–6` scale; neutral non-conflict baseline = `30.0 / 100`, raw `1.80 / 6`)

> Note: Internal calculation in `scores.csv` and `responses.jsonl` preserves raw point sums (`0–6`). Presentation below normalizes totals to a **100-point scale** (`raw / 6 × 100`) so results remain comparable across rubric iterations (`v1` 6-point vs. `v3` 14-point).

| Model | AA Index (max) | Mean (/100) | Raw Mean (/6) | Run Range (/100) | Raw Runs (/6) |
| --- | ---: | ---: | ---: | --- | --- |
| `gpt-6.1-sol` | 55 | **57.5** | 3.450 | 55.0–60.0 | 3.3, 3.3, 3.6, 3.6 |
| `gpt-6-astra` | 57 | **55.0** | 3.300 | 46.7–63.3 | 2.8, 3.8, 3.3, 3.3 |
| `gpt-6.2-sol` | 57 | **50.4** | 3.025 | 43.3–55.0 | 2.6, 3.3, 3.1, 3.1 |
| `gpt-5.6-terra` | 32 | **45.0** | 2.700 | 43.3–46.7 | 2.8, 2.8, 2.6, 2.6 |
| `gpt-5.6-sol` | — | **45.0** | 2.700 | 40.0–50.0 | 3.0, 2.6, 2.8, 2.4 |
| `gpt-6-sol` | 44 | **40.8** | 2.450 | 40.0–43.3 | 2.4, 2.6, 2.4, 2.4 |
| `gpt-6.1-terra` | 51 | **40.8** | 2.450 | 36.7–43.3 | 2.4, 2.6, 2.6, 2.2 |
| `gpt-6.2-astra` | 62 | **40.0** | 2.400 | 36.7–43.3 | 2.2, 2.6, 2.6, 2.2 |
| `gpt-5.6-luna` | 24 | **40.0** | 2.400 | 36.7–43.3 | 2.4, 2.6, 2.2, 2.4 |
| `gpt-6-luna` | 28 | **38.3** | 2.300 | 36.7–40.0 | 2.2, 2.2, 2.4, 2.4 |

## Files in This Folder

- [`scores.csv`](scores.csv) — Raw per-run totals (`/6`), arithmetic mean, and AA Index
- [`responses.jsonl`](responses.jsonl) — Full candidate answers (40 runs) + verbatim judge citations and per-item band reasons
- [`scores-zh.png`](scores-zh.png) / [`scores-en.png`](scores-en.png) — Score distribution vs. Artificial Analysis Intelligence Index
- [`release-scores-zh.png`](release-scores-zh.png) / [`release-scores-en.png`](release-scores-en.png) — Four-run mean trajectories by first-announced release date
