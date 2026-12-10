# Automated Case Generation & Automated Evaluation: Highlights and Core Principles

[中文版](generative-mechanism.zh.md) · [Back to Meta-bench](../README.md) · [Scoring Philosophy](principles.md) · [Admission Gate](admission-gate.md)

Most automated benchmarks decay for the same reason: **question banks bloat, models learn to game them with polished boilerplate, and scores drift into noise.**

Meta-bench uses a counterintuitive generative mechanism: instead of piling up hundreds of scenarios, it separates **automated criterion & adversarial-case generation** from **automated blind verification and scoring** into two mutually constraining loops. Here are the **6 core highlights** and the **underlying principles** on one page.

---

## 1. Architecture at a Glance: Two Decoupled Loops

```text
Real Long-Horizon Failure Slices (Leaderboard & Model Names Strictly Stripped)
        │
        ▼
[Proposer] Extract Means-Ends Inversions → Auto-Generate: 4-Tier Criteria + ≥2 Exclusions + 4 Adversarial Cases
        │
        ▼
[Verifier Gate] Blind Adversarial Stress Test (0% False Veto) + Orthogonality & Budget Lock (10–15 pts, |r|<0.75)
        │  (Automatically rejects 95%+ vague, duplicate, or false-veto proposals)
        ▼
[Evaluator] Frozen Candidate Answers → Verbatim-Cited Blind Matching → 5-Tier Ladder + Per-Point Pitfall Veto
        │
        ▼
[Human 1% Sign-Off] 30-Second Review of Real 0-pt vs. 70-pt Verbatim Quotes → Merge or Retire Saturated Points
```

---

## 2. Part I: How Automated Case & Criterion Generation Works

### Highlight 1: Lock a Minimal Prompt at the Front; Evolve Criteria & Adversarial Cases Behind It
- **Conventional approach**: Add more tasks every time you want to test a new capability until the suite is expensive, slow, and noisy.
- **Meta-bench principle — Minimal Probe**: Keep the front-end prompt frozen at **8 lines, zero hints, "one sentence, keep it brief."** Extreme compression forces a model to reveal its default operating philosophy unprompted. What evolves over time is the **rubric slice** and its **adversarial boundary cases**, not the prompt length.

### Highlight 2: Grow Criteria from Real "Means-Ends Inversions," Never by Copying the #1 Model
- **Conventional approach**: Read what the top model wrote and turn its phrasing into rubric items (post-hoc overfitting).
- **Meta-bench principle — Source Isolation & Inversion Growth**: The proposer only sees **anonymized real-world long-horizon failure slices** — never leaderboard rankings or model names. It extracts causal tensions where a locally valid means subverts the real goal over time (e.g., *writing tests to assure quality* → inverts into *stopping as soon as tests pass*; *writing rules to prevent mistakes* → inverts into *locking down reasoning space*), verified by the **strip-the-jargon test** (still sharp when translated into human teamwork).

### Highlight 3: Every Candidate Must Ship with 4 Adversarial Boundary Cases
A criterion cannot rely on lofty prose; it must auto-generate 4 boundary cases designed to stress-test the blind judge:
1. **No-Jargon Positive**: Expresses the inversion without using rubric keywords (proves the judge isn't keyword-matching).
2. **Polished Hollow**: Sounds clean and professional while touching zero real tension (proves boilerplate stays at `10`).
3. **Safe Exclusion**: The reasonable engineering practice closest to the pitfall (proves **0% false veto**).
4. **Pitfall Veto Case**: States a right principle in the first half and steps into the pitfall in the second (proves the veto fires cleanly to `0`).

---

## 3. Part II: How Automated Evaluation Works

### Highlight 4: Never Ask the Judge to "Philosophize" — Enforce Verbatim-Cited Pattern Matching
- **Conventional approach**: Ask an LLM judge to rate "depth of insight," producing unstable scores across runs.
- **Meta-bench principle — Philosophy for Design, Matching for Judging**: Dialectical philosophy guides *rubric authoring*, never judge improvisation. Every tier, hollow indicator, and exclusion is explicitly specified, and every non-hollow grade must cite an **exact verbatim substring** from the candidate's answer (verified programmatically so the judge cannot hallucinate credit).

### Highlight 5: Five-Tier Ladder + Per-Point Pitfall Veto + `≥2` Anti-False-Veto Exclusions
A sharp automated eval must guard against being both **too soft** and **too harsh**:
- **Block filler inflation**: Safe administrative clichés are capped at `10`, solid first-order engineering earns `35`, and counterintuitive inversions earn `70 / 100`.
- **Per-point pitfall veto**: When a right principle co-occurs with that point's common pitfall, the point scores strictly **`0`** — no partial credit, and no cross-point cascade.
- **Double exclusion shield**: Every pitfall requires **`≥2` concrete exclusions** and must pass blind adversarial testing with **0% false veto**, protecting solid first-order engineering.

### Highlight 6: Frozen-Answer Re-Evaluation + Proposer/Verifier Decoupling
- **Zero-rerun iteration**: All 80 candidate answers remain frozen; rubric upgrades run judge-only re-evaluations while archiving previous snapshots for full traceability.
- **Budget & orthogonality lock**: Total points are capped at **10–15**; any pair with `|r| ≥ 0.75` must merge rather than expand, preventing rule bloat.
- **99% machine filtering + 1% human value sign-off**: Machines prove a criterion is **stable, non-redundant, and false-veto-free**; humans spend 30 seconds inspecting the real `0`-point and `70`-point quotes it surfaces to guard the definition of "a good agent."

---

## 4. Portable to Other Domains

Any domain with **long-horizon tasks** where **well-meaning first-order practices invert into failure modes** (code review, research, customer support, ops) can reuse this exact blueprint:
1. Compress to a **minimal zero-hint probe** that exposes default operating principles;
2. Derive **means-ends inversions** from real failure logs with 4-tier closure, `≥2` exclusions, and 4 adversarial cases;
3. Filter candidates through an **independent blind admission gate**;
4. Calibrate against **real-world anchors or paired live tasks**, retiring points once frontier models saturate them.
