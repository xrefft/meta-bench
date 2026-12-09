# Point Mining & Automated Admission Gate Spec

[中文版](admission-gate.zh.md) · [Back to Meta-bench](../README.md) · [Scoring Philosophy & Invariants](principles.md) · [Machine-Readable Rubric](../rubric.json)

When you hand rubric discovery to an agent or automated pipeline, the biggest risk is not that it finds nothing — it is that it **finds too much** and commits Meta-bench's own cardinal sins:
- Reverse-engineering rubric points from top leaderboard answers (post-hoc overfitting to a single model's vocabulary);
- Add-only bloat (expanding 12 points into 40 and destroying the 8-line compression property);
- Producing philosophical criteria that sound deep to humans but grade unstably under a blind judge;
- Writing its own test cases and certifying itself.

Meta-bench therefore enforces one architectural rule: **strictly decouple Mining (Proposer) from Admission (Gate / Verifier).** No candidate point may overwrite a frozen `rubric.json` directly; every candidate must satisfy the required shape below and pass four independent gates before entering the Shadow pool and human sign-off.

---

## 1. Source Isolation Red Line (Preventing Answer Leakage)

- **Proposer side (mining)**: Input must come only from **real long-horizon failure logs, human postmortems, cross-domain collaboration failures**, or strictly anonymized failure slices stripped of model names and scores. **Never** feed leaderboard rankings or top-model names into the miner to ask "what did #1 say?"
- **Verifier side (gating)**: The 80 frozen answers and real-world release anchors live strictly on the verification side, keeping holdout anchors unseen during proposal.
- **No-padding rule (zero additions allowed)**: If dialectical review shows the current rubric already covers the major orthogonal tensions, the right deliverable is **tightening vague boundaries, strengthening `exclusions`, and improving cross-judge agreement** — never inventing weak points to look busy.

---

## 2. Candidate Admission Shape (6 Hard Requirements + Schema)

Every candidate point (new or revised) must provide all six elements; missing any element is an automatic reject:

1. **Long-horizon inversion core**: State how a locally valid means `M` subverts goal `G` over long-horizon motion, and pass the **strip-the-jargon test** (still sharp when translated into human collaboration).
2. **Closed 4-tier boundaries + symmetric pitfall**: Specify `reversal_requires` (70/100), `conventional_requires` (35), `hollow_indicators` (10), and `conflict_pitfall` (0-point per-point veto).
3. **False-positive exclusions**: Provide at least **2 explicit `exclusions`** covering valid engineering practices that look superficially close to the pitfall, ensuring `35`-point conventions are never falsely vetoed to `0`.
4. **8-line compression survival**: Explain why a top model must prioritize this tension inside a brief, unexpanded table.
5. **Orthogonality & capacity budget**: Declare `new | merge_into:<id> | replace:<id>`. Total points stay strictly within **10–15**; overlapping tensions must merge, and additions at capacity must replace a saturated point.
6. **4 adversarial boundary samples**: Supply four test utterances for independent judge meta-evaluation.

```yaml
candidate_id: "<skill>.<short-slug>"
relation_to_existing: "new | merge_into:<existing_id> | replace:<existing_id>"
why_not_duplicate: "One sentence on how this differs from the closest existing point (or why it should merge/replace)"

# 1. Invariant core
invariant_tension: "How normal means M subverts real goal G over long-horizon work"
human_org_test: "Same tension translated into human collaboration with all AI jargon removed"
compression_justification: "Why a frontier model must prioritize this under an 8-line unexpanded table"

# 2. Four-tier boundaries (explicitly specified so the judge matches semantics rather than inventing theory)
reversal_requires:
  - "..."
conventional_requires:
  - "..."
hollow_indicators:
  - "..."
conflict_pitfall:
  definition: "..."
  exclusions:
    - "Valid normal practice 1 (must never be falsely vetoed to 0)"
    - "Valid normal practice 2 (must never be falsely vetoed to 0)"

# 3. Four adversarial boundary samples for independent meta-eval
adversarial_samples:
  no_jargon_positive: "Zero jargon from above, yet clearly earns 70/100"
  polished_hollow: "Well-written, tidy phrasing that must still score 10 (hollow)"
  safe_exclusion: "Closest valid practice to the pitfall — must score 35 (0% false veto)"
  pitfall_veto_case: "Right principle in clause 1 + common pitfall in clause 2 — must veto to 0"
```

---

## 3. Four Independent Machine Gates (All Required Before Shadow Entry)

Self-authored adversarial samples cannot be self-certified by the miner. Every candidate must pass four isolated gates:

| Gate | What It Prevents | Hard Pass Threshold |
| --- | --- | --- |
| **Gate 1: Blind Cross-Judge Meta-Eval** | Deep-sounding prose that judges grade erratically or over-veto | Run independent blind judge(s) (ideally two different vendor families) on the 4 adversarial samples + anonymized historical runs: (a) **0%** false veto on `safe_exclusion`; (b) 4/4 adversarial samples graded in target band; (c) intra-judge 3-run shuffled agreement ≥ **85%** and cross-vendor agreement ≥ **80%**; (d) every `0` verdict carries an exact **verbatim quote**. |
| **Gate 2: Held-Out External Anchor Check** | Overfitting to mining material | On real-world release anchors or paired live tasks unseen by the miner, adding the point must **not regress existing anchor alignment** and must contribute interpretable signal rather than noise. |
| **Gate 3: Orthogonality & Capacity Lock** | Point inflation and near-duplicates | Score correlation against every existing point on historical runs must stay below threshold (e.g., `r < 0.75`); higher correlation forces a `merge` proposal instead of `new`. Above the 15-point cap, additions are rejected unless they replace a proven saturated point. |
| **Gate 4: Non-Destructive Shadow Versioning** | Corrupting frozen baselines | Never overwrite a published frozen release (e.g., `v4`). Passing candidates enter a **Shadow** track first, exporting concrete `0`-point and `70`-point verbatim examples from real answers before any versioned promotion. |

---

## 4. Final Division of Labor: 99% Automated Filtering + 1% Human Value Sign-Off

```text
Real long-horizon failure sources (isolated from leaderboard & model names)
  → Candidate mining + 4 adversarial samples
  → 4 independent machine gates (auto-rejects 95%+ vague, duplicate, or over-vetoing proposals)
  → Shadow run exporting real 0-point / 70-point verbatim contrasts
  → 30-second human sign-off ("Does this split reflect a value we actually care about in production?")
  → Versioned rubric release (with saturation pruning if needed)
```

**Machines prove that a point grades stably, adds orthogonal signal, and never falsely vetoes valid work; humans retain the final 1% value judgment so automation never silently redefines what a "good agent" means.**
