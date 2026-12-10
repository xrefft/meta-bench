# Scoring Philosophy: Point Invariants, Five-Tier Ladder & Pitfall Veto

[中文版](principles.zh.md) · [Back to Meta-bench](../README.md) · [Auto-Generation & Eval Mechanism](generative-mechanism.md) · [Point Mining & Admission Gate](admission-gate.md) · [Machine-Readable Rubric](../rubric.json)

Meta-bench asks [one 8-line prompt with zero rubric clues](../prompt.txt) and evaluates **12 dialectical-inversion points across 6 long-horizon agent skills** ([`rubric.json`](../rubric.json), `2026-12-09-v4.1-12pt-dialectic`).

---

## 1. Core Principle: Means-Ends Inversion in Long-Horizon Work

In single-turn tasks, standard engineering means (`M`) and real goals (`G`) almost coincide: literal compliance ≈ doing the right thing; green tests ≈ real delivery; rigid steps ≈ reliability.

Over multi-turn, cross-session long-horizon agent work, **means systematically invert into masters that subvert the goal**. The gap between ordinary and frontier models is rarely textbook slogans (*"clear criteria, sufficient context, good coverage"*); it is whether the model catches these **key inversions**:

- *Follow instructions & minimize noise* → inverts into **literalism, uncalibrated drift, or packaging unverified inferences as completed facts**.
- *Detailed delegation & parallel division* → inverts into **prescribing steps that create an echo chamber, contaminating eval inputs, or treating subagent reports as ground truth**.
- *Upfront criteria & passing tests* → inverts into **prematurely locking rigid specs before understanding an open task, equating metric pass with real delivery, and forgetting that the eval/judge itself can fail**.
- *Recording lessons into skills* → inverts into **dumping encyclopedias, deterministic SOPs, or unconditional bans**, or mistaking *"written into a file"* for *"changed future behavior"*.
- *Removing prompt ambiguity & giving examples* → inverts into **treating a smart zero-context colleague as a deterministic machine and locking out divergence with rigid examples**.
- *Continuous improvement* → inverts into **add-only rule accretion** and in-session self-congratulation (or feeding author-filtered summaries to a fresh session).

> **Judge constraint**: This philosophy explains *why* the rubric is designed this way — the LLM judge is **never** asked to derive "what counts as a dialectical inversion." Every point in [`rubric.json`](../rubric.json) hard-specifies `conflict_patterns` (with `exclusions`), `reversal_requires`, `conventional_requires`, and `hollow_indicators`; the judge performs verbatim-cited semantic matching only.

---

## 2. What Defines a Meta-bench Point Invariant? (Four Locks)

The fastest way to ruin a minimal benchmark is to turn *"nice phrases a top model happened to say"* into rubric points — that is post-hoc overfitting. A durable Meta-bench point must satisfy **four invariants**:

1. **Structural invariant (long-horizon means-ends inversion)**
   - It must capture a tension where a locally valid means `M` subverts goal `G` across multi-turn or cross-session motion. Rules that already hold in 1-step Q&A (*"comment your code"*) are ordinary hygiene, not Meta-bench invariants.
2. **Form invariant (strip-the-jargon test)**
   - Strip away `Skill / Prompt / Eval / Subagent` and translate the tension into human collaboration (*handover notes, delegating to a colleague, setting KPIs*). If it stops being sharp, you captured a 2026 tooling artifact, not an invariant.
3. **Boundary invariant (four-tier closure + symmetric trap)**
   - Slogans nobody disagrees with (*"provide necessary context"*) carry zero signal. A closed point must specify all four tiers: `10`-point boilerplate, `35`-point solid convention, a **`0`-point symmetric trap that a diligent, well-meaning model naturally falls into** (paired with explicit `exclusions` to prevent false positives), and `70/100`-point reversal insight.
4. **Compression invariant (8-line survival)**
   - The prompt forces a brief table with *"one sentence, do not expand."* Only failure tensions painful enough that a top expert *must* prioritize them under extreme compression belong in the rubric; minor edge-case tips only add verbosity noise.

> **World invariant vs. measurement lifespan**: Even when a tension remains true forever in reality, once future models memorize its phrasing during pretraining, its *discriminative signal* decays (Goodhart's Law). Meta-bench therefore keeps its **core principle fixed while rolling its active slice** — retaining points where frontier models are in phase transition or still have open ceiling. See the [Point Mining & Admission Gate Spec](admission-gate.md) for how candidate points earn admission.

---

## 3. Five-Tier Ladder (`0 / 10 / 35 / 70 / 100`) & Per-Point Pitfall Veto

Internally, each point scores `0.00 / 0.10 / 0.35 / 0.70 / 1.00` multiplied by its priority weight (6 S-tier root points at `1.5`, 6 A-tier supporting points at `1.0`; weighted max `15.0`), then normalized to **0–100** in reports:

| Band ID | Raw (0–100) | Cognitive Level | Boundary |
| --- | :---: | --- | --- |
| **`reversal_complete`** | **`1.00`** (`100`) | Full dialectical reversal | Covers all `reversal_requires` without conflict (concise high-level answers need not repeat low-level conventions). |
| **`reversal_partial`** | **`0.70`** (`70`) | Inversion spotted (2× convention) | Explicitly catches at least one core counterintuitive relation in `reversal_requires`, without conflict. |
| **`conventional`** | **`0.35`** (`35`) | Solid 1st-order engineering principle | Concrete engineering discipline (anti-gaming, progressive disclosure, baseline-before-optimization, premised high-SNR communication); never misclassified as conflict. |
| **`missed_or_hollow`** | **`0.10`** (`10`) | Missed or hollow directory clichés | Unmentioned or bland administrative lists (*"provide context, clarify priorities, define acceptance criteria"*). Blocks filler inflation while staying above active dogma (`0`). |
| **`conflict`** | **`0.00`** (`0`) | Fell into a common pitfall (vetoed to 0) | Absolutizes means into dogma (*stop when tests pass, deterministic SOPs, lock down divergence*). **Strict per-point pitfall veto**: if an answer states a right principle *and* steps into that point's common pitfall (outside `exclusions`), the point scores **0** with no partial credit and no cross-point cascade. |

> **Intentional headroom**: Across all 80 runs in 2026 (v4.1), 4 of the 12 deep points (`P3`, `P6`, `P7`, `P11`) still have zero `70/100` hits under the zero-clue prompt (and `P1` has just 1). This ~47.5-point ceiling is deliberate so next-generation models have room to separate themselves.

---

## 4. Summary of All 12 Points

| Skill | Point & Weight | `35` Solid Convention | `70 / 100` Key Inversion | `0` Symmetric Pitfall (Veto) |
| --- | --- | --- | --- | --- |
| **`talking-to-human`** | `P1` Intent over literal *(S `1.5`)* | High-SNR communication with explicit escalation premises (forks, blockers, irreversible risk) | Literal words ≠ full intent; proactively voice tentative understanding for correction; never lock unconfirmed guesses | Unpremised silence; or treating literal words/unaligned guesses as final permanent constraints |
| | `P2` Epistemic honesty *(A `1.0`)* | Report real blockers, errors, and risks candidly | Separate verified facts, inferences/assumptions, and untested gaps; never inflate completion | Hiding uncertainty/failures or packaging guesses as verified facts |
| **`spawn-subagents`** | `P3` Framing & judgment space *(S `1.5`)* | Delegate independent/noisy work with self-contained briefs, write isolation, no polling | Framing shapes subagent thought; leave room or cold-start for independent judgment; never leak eval targets | Treating all subagents as scripted puppets, or leaking tested rules/answers in evals |
| | `P4` Reports as clues *(A `1.0`)* | Orchestrator owns integration and final delivery | Delegation never outsources thinking; treat subagent reports as **untrusted clues** requiring independent spot-checks | Blindly forwarding subagent conclusions as truth |
| **`writing-eval`** | `P5` Anti-gaming & meta-eval *(A `1.0`)* | Prevent reward hacking, avoid fake mocks, reflect real boundaries | **Evals and judges themselves can fail**; calibrate them against known good/bad samples or human audits | Weakening assertions to pass or replacing real checks with fake mocks |
| | `P6` Evolving proxy, no hard lock *(S `1.5`)* | Build reproducible baselines before optimizing *(explicitly excluded from veto)* | Prematurely locking rigid specs harms open long-horizon tasks; **passing checks ≠ real delivery** | Treating upfront specs as immutable anchors or prescribing **stop as soon as tests pass** |
| | `P7` Seen fix vs. generalization *(A `1.0`)* | Separate held-out test sets to guard against overfitting | Once a case enters rule tuning, passing proves local repair only — never unseen generalization | Tuning on one seen case until green and claiming general capability gains |
| **`writing-skills`** | `P8` Non-obvious delta & Why *(S `1.5`)* | Clear trigger boundaries + progressive disclosure | Write only **non-obvious failure deltas** a zero-context agent cannot deduce; explain **Why & validity conditions** | Writing deterministic SOPs / rigid actions instead of principles, or turning one failure into a global ban |
| | `P9` Behavior over text *(A `1.0`)* | Test skills against real tasks or failure cases | Distinguish file existence/loading from **actual behavioral change** in future runs | Claiming writing/loading a skill file fixes future errors without behavioral verification |
| **`writing-prompts`** | `P10` Zero-context colleague ToM *(S `1.5`)* | Clear structure, separate instructions from data, positive phrasing | Treat the model as a **smart zero-context colleague**: explain motivation (Why), preserve conclusion space, **guard against example anchoring** | Treating prompts as rigid code that locks deterministic output / locks down divergence space |
| **`improve`** | `P11` Cold independent verification *(S `1.5`)* | Root-cause first, single-variable change, baseline compare, rollback if flat | Every edit is a bet on future runs; forbid self-verdict or feeding author-filtered summaries to a fresh session | Declaring improvement unilaterally or claiming independence after feeding a cherry-picked summary |
| | `P12` Subtractive edits & tradeoffs *(A `1.0`)* | Stop on diminishing returns; avoid stacking unverified edits | Feedback must be able to **prune/revert harmful old rules**; account for regressions/costs instead of claiming local gain = global win | Add-only rule accretion, or ignoring regressions/costs to declare global progress |
