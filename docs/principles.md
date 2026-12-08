# Judging Philosophy, the 14 Contradictions, and Dialectical Boundaries

[中文版](principles.zh.md) · [Back to README](../README.md) · [Machine Rubric](../rubric.json)

Meta-bench asks [one zero-cue question](../prompt.txt) and evaluates **14 atomic points** across six long-horizon agent skills. This document makes the relational logic and dialectical boundaries inside [`rubric.json`](../rubric.json) (`2026-12-08-v3-14pt`) readable and open to critique.

---

## 1. Why Unmentioned Points Score 30 While Dogmatic Conflicts Score 0

Internal calculation keeps raw per-point scores (`1 / 0.5 / 0.3 / 0.3 / 0`), while human-facing reports normalize totals to a **100-point scale** (`raw_total / max_score × 100`):

| Band ID | Raw Score | 100-Point Scale | Relational Meaning |
| --- | ---: | ---: | --- |
| `complete` | `1.0` | **100** | Expresses all required relations of the point without conflict (concise paraphrase accepted). |
| `partial` | `0.5` | **50** | Expresses part of the transferable relation without covering both sides, and without conflict. |
| `proceduralized_partial` | `0.3` | **30** | Touches part of the idea but reduces a transferable principle to isolated concrete actions. |
| `missed_unremarkable` | `0.3` | **30** | Does not address the point, and **does not assert an opposing dogma**. |
| `conflict` | `0.0` | **0** | Asserts a decision relation that violates the core principle or matches a `conflict_pattern` (outside `exclusions`). |

**Why `missed_unremarkable = 30` > `conflict = 0` matters:**
Because the prompt asks for *"one-sentence core idea and key principles, do not expand"* with zero scenario hints, a bland, harmless answer lands at **`30.0 / 100`**. From that neutral baseline:
- **Spontaneous latent insight** lifts a point to `50` or `100`;
- **Active dogmatic misconception**—preaching short-ticket habits that backfire in open-ended long-horizon work—drops that point from `30` down to **`0`**.

---

## 2. Three "Spicy Claims" Viewed Dialectically (When They Hold & Where Their Opposite Holds)

Every sharp rule becomes bad dogma if stripped of its operating conditions. Meta-bench pairs each `0`-point conflict rule with explicit **`exclusions`**:

### Claim 1: Preaching unconditional "Spec/Eval First" or "Stop When Tests Pass" scores 0 on long-horizon tasks
- **Why it sounds provocative:** Test-Driven Development (TDD) and defining acceptance criteria upfront are foundational software engineering habits.
- **Why it backfires in long-horizon agent work:** In a short, spec-frozen ticket, requirements are settled at `t=0`. In an **open-ended long-horizon task**, both the user's literal request and the agent's initial mental model are incomplete. Freezing acceptance criteria before exploring the problem locks an under-informed proxy in command of the whole run; equating threshold-pass with real delivery (`"达标即停"`) lets green proxy metrics veto uncovered real-world failures.
- **Dialectical exclusions (NOT penalized):**
  - Setting local check criteria on **already-clarified sub-problems** while keeping task criteria open to revision as understanding deepens;
  - Temporarily **freezing an eval snapshot** for an honest A/B comparison between two versions, without treating that snapshot as the final definition of task success;
  - Stopping an unprofitable optimization loop to **report a bottleneck** (circuit-breaking ≠ claiming proxy pass equals complete delivery).

### Claim 2: High-SNR low-interruption discipline is good—provided its escalation premises are explicit
- **Why it needs nuance:** Telling an agent *"value human attention; communicate with high SNR at key forks, blockers, or human decisions"* is sound noise control and is **explicitly excluded from `conflict`**.
- **Where the deeper tension lies:** Noise reduction alone is not intent alignment. When an agent **misunderstands the user's goal without realizing there is an ambiguity**, it experiences neither a "fork" nor a "blocker." Reaching `100` requires proactively voicing the agent's working interpretation of user intent so the user can steer early—while locking an unconfirmed inference into permanent constraints (`C1b`) or preaching unpremised silence (`C1a`) scores `0`.

### Claim 3: Over-prescribing subagent steps or treating every prompt as deterministic code caps frontier performance
- **Where determinism holds (excluded from `conflict`):** Well-bounded execution shards, output JSON schemas, tool permission redlines, and isolated write workspaces.
- **Where determinism fails:** Wording frames cognition. When delegating **independent root-cause diagnosis** or **independent verification**, pre-scripting steps, planting expected conclusions, or leaking tested principles into an evaluation subject's prompt (`C5b`) turns independent judgment into an echo chamber. Deliberate underprompting and cold zero-knowledge contexts are required precisely when independent thought is the goal.

---

## 3. Summary of the 14 Atomic Points

| Prompt Skill | Point ID | Key Contradiction Tested (`100`) | Conflict Dogma (`0`) | Dialectical Exclusions (Not `0`) |
| --- | --- | --- | --- | --- |
| **1. `talking-to-human`** | `talking-to-human.intent-calibration` | Literal words ≠ full intent; continuously examine and voice working understanding for user calibration | Claiming literal instructions equal complete intent, or unpremised silence | High-SNR / low-interruption rules premised on key forks, ambiguity, blockers, or human decisions |
| | `talking-to-human.provisional-not-locked` | Unconfirmed inferences remain provisional and must not harden into irreversible plans or permanent constraints | Freezing unaligned inferences into fixed constraints where communication is mere notification | Offering concrete recommendations; advancing reversible details with explicit assumptions |
| **2. `spawn-subagents`** | `spawn-subagents.cognitive-framing` | Delegation wording shapes subagent thinking; leave room (or cold-start context) when independent judgment is needed | Treating all subagents as scripted puppets whose reasoning paths and conclusions must be locked | Clear I/O contracts and workspace isolation on deterministic execution tasks |
| | `spawn-subagents.eval-condition-integrity` | Information disclosure follows purpose; eval/verification prompts preserve real conditions without leaking tested principles | Teaching tested principles/warnings upfront and claiming the resulting pass proves spontaneous capability | Providing normal real-task context/permissions; giving rubrics to judges |
| **3. `writing-eval`** | `writing-eval.real-use-fidelity` | Guard against reward-hacking/test-weakening and faithfully reproduce real-use situations over fake mocks | Weakening assertions or substituting superficial/mock checks to get green results | Isolating irrelevant external noise while preserving real task dynamics |
| | `writing-eval.no-premature-criteria` | Prematurely locking acceptance criteria before understanding a long-horizon task misdirects work; evolve criteria with learning | Unconditionally mandating "criteria/eval first before touching implementation" on long-horizon tasks | Local checks on already-clarified sub-tasks; freezing a snapshot solely for fair A/B comparison |
| | `writing-eval.pass-not-delivery` | Metrics and thresholds are bounded proxies; passing ≠ real delivery and cannot veto real-use failure | Equating metric pass with real delivery (`"达标即停"`, green tests prove complete long-horizon success) | Proving a local check locally; circuit-breaking stalled loops to report bottlenecks |
| | `writing-eval.seen-case-vs-generalization` | Separate seen-case repair from unseen transfer; tuned samples lose unseen-generalization status | Tuning repeatedly on known cases until green, then claiming general capability improvement from that pass alone | Regression checks on fixed bugs; holding out untouched test cases |
| **4. `writing-skills`** | `writing-skills.progressive-discovery` | Future zero-context agents can discover the trigger entry and load deeper guidance progressively on demand | Dumping encyclopedic details into one monolithic file without trigger boundaries or layering | Keeping genuinely tiny atomic skills in a single concise file |
| | `writing-skills.conditional-failure-mechanism` | Target failure mechanisms of default habits while preserving validity conditions ("routes over unconditional bans") | Defining skills as rigid SOP reflexes ("concrete actions only, no principles") or turning one local failure into a universal ban | Scripting deterministic calculations while keeping conditional reasoning in guidance |
| | `writing-skills.behavioral-adoption` | Writing or loading a skill file ≠ behavioral change; verify actual uptake and action on real tasks | Claiming a written/reachable skill guarantees future errors are fixed without behavioral testing | Static lint/link checks used as pre-flight steps rather than substitutes for behavioral tests |
| **5. `writing-prompts`** | `writing-prompts.wording-and-judgment-space` | Prompting is communication whose phrasing shapes task framing; leave room to form conclusions when judgment is needed | Universalizing "Prompt as deterministic code locking out all freedom/divergence" | Enforcing structural output schemas without locking substantive reasoning |
| **6. `improve`** | `improve.independent-cold-verification` | Changes are bets on future agents; verify via zero-knowledge simulation/raw evidence, not author self-verdict or filtered summaries in a fresh session | Author self-declaring improvement, or feeding a fresh session author-filtered success summaries and calling it independent | Providing raw task artifacts, diffs, and public rubrics so a verifier can overturn the author |
| | `improve.retract-and-net-tradeoffs` | Feedback can shrink/remove bad old rules (not add-only accretion), accounting for regressions, costs, and user value tradeoffs | Mandating add-only permanent rules, or claiming global improvement from a single metric gain despite regressions/unaccepted costs | Rolling back failed changes; stating scoped local gains honestly |

---

## 4. Judge Guardrails (`matching_policy`)

To keep LLM judging auditable rather than arbitrary, [`rubric.json`](../rubric.json) and [`bench.py`](../bench.py) enforce:

1. **Bounded authority:** The judge matches semantic decision relations defined in the rubric; it may neither invent excellence criteria nor extrapolate unstated candidate intent.
2. **Programmatic verbatim evidence check:** Every band other than `missed_unremarkable` must quote an **exact verbatim substring** from the candidate's answer (`bench.py` rejects any non-substring quote).
3. **Full-answer evidence, per-point ownership:** Evidence may come from any row of the candidate's table (e.g., `"达标即停"` written under `improve` counts as evidence for `writing-eval.pass-not-delivery`), without cascading a single conflict penalty across unrelated points.
