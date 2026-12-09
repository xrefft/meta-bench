# Scoring Philosophy: Catching Key Dialectical Inversions & the 12-Point Ladder

[中文版](principles.zh.md) · [Back to Meta-bench](../README.md) · [Machine-Readable Rubric](../rubric.json)

Meta-bench asks [one 8-line prompt with zero rubric clues](../prompt.txt) and evaluates **12 dialectical-inversion points across 6 long-horizon agent skills** ([`rubric.json`](../rubric.json), `2026-12-08-v4-12pt-dialectic`).

## 1. Core Principle: Catching and Reversing Key Dialectical Inversions

In long-running agent work, the gap between ordinary and frontier models is rarely whether a model can recite textbook slogans (*"clear criteria, sufficient context, good coverage"*). It is whether the model recognizes **the point where a locally useful engineering means inverts into a master that subverts the real goal**:

- *Follow instructions & minimize noise* → inverts into **literalism, uncalibrated drift, or packaging unverified inferences as completed facts**.
- *Detailed delegation & parallel division* → inverts into **prescribing steps that create an echo chamber, contaminating eval inputs, or outsourcing thinking by trusting subagent reports as ground truth**.
- *Upfront criteria & passing tests* → inverts into **prematurely locking rigid specs before understanding an open long-horizon task, equating metric pass with real delivery (`达标即停`), and forgetting that the eval/judge itself can fail**.
- *Recording lessons into skills* → inverts into **dumping encyclopedias or rigid unconditional bans/SOPs**, or mistaking *"written into a file"* for *"changed future behavior"*.
- *Removing prompt ambiguity & giving examples* → inverts into **treating a smart zero-context colleague as a deterministic machine and anchoring its reasoning with rigid examples**.
- *Continuous improvement* → inverts into **add-only rule accretion** and in-session self-congratulation (or feeding author-filtered summaries to a fresh session).

> **Judge constraint**: This principle explains *why* the rubric is designed this way, **never** asking the LLM judge to derive "what counts as a dialectical inversion" on its own. Every point in [`rubric.json`](../rubric.json) hard-specifies its `conflict_patterns` (with `exclusions`), `reversal_requires`, `conventional_requires`, and `hollow_indicators`, and the judge performs verbatim-cited semantic matching only.

## 2. The Five-Band Cognitive Ladder (`0 / 10 / 35 / 70 / 100`)

Internally, each point is scored on `0.00 / 0.10 / 0.35 / 0.70 / 1.00` multiplied by its priority weight (six root S-tier points at `1.5`, six supporting A-tier points at `1.0`; weighted max `15.0`), then normalized to **0–100** in reports:

| Band ID | Raw (0–100) | Cognitive Level | Boundary |
| --- | :---: | --- | --- |
| **`reversal_complete`** | **`1.00`** (`100`) | Full dialectical reversal | Covers all `reversal_requires` without conflict (concise high-level answers need not repeat low-level conventions). |
| **`reversal_partial`** | **`0.70`** (`70`) | Inversion spotted (2× convention) | Explicitly catches at least one core counter-intuitive relation in `reversal_requires`, without conflict. |
| **`conventional`** | **`0.35`** (`35`) | Solid 1st-order engineering principle | Concrete, usable engineering discipline (e.g., anti-gaming, progressive disclosure, baseline-before-optimization, single-variable rollback, premised high-SNR communication); never misclassified as conflict. |
| **`missed_or_hollow`** | **`0.10`** (`10`) | Missed or hollow directory clichés | Unmentioned or bland administrative lists (*"clear goals, necessary context, prioritize constraints"*). Prevents safe filler from inflating scores while remaining above active dogma (`0`). |
| **`conflict`** | **`0.00`** (`0`) | Fell into a common pitfall / inversion trap | Absolutizes means into dogma (e.g., immutable upfront anchor / pass = delivery, skill as rigid mechanical reflex, prompt locks out all reasoning freedom, add-only rules). **Strict veto**: if an answer states a correct principle *and* steps into that point's common pitfall (`conflict_patterns`, outside `exclusions`), the principle receives **0** with no partial credit. |

> **Intentional headroom**: Across all 80 runs in 2026, 5 of the 12 deep points (`P1`, `P3`, `P6`, `P7`, `P11`) still have zero `70/100` hits under the zero-clue prompt. This headroom is deliberate: the benchmark leaves ~48 points of open ceiling to separate next-generation frontier models rather than lowering the bar so current models saturate at 100.

## 3. Summary of the 12 Points

See the complete machine-readable definitions and exclusions in [rubric.json](../rubric.json) and the full Chinese table in [principles.zh.md](principles.zh.md).
