# Reproduction Guide, Chart Engine & Mandatory Report Standard

[中文版](reproduce.zh.md) · [Back to README](../README.md)

Both [`bench.py`](../bench.py) and the chart generator [`charts.py`](../charts.py) follow a **stdlib-first, raw-math / 100-point-presentation** design: internal files store weighted raw per-point scores (v4: `0 / 0.10 / 0.35 / 0.70 / 1.00`, S-tier `1.5` / A-tier `1.0`), while every report and chart normalizes scores to **`0–100`** (`10.0` hollow baseline / `35.0` conventional line).

---

## 1. Mandatory Two-Chart Report Standard & Rendering Architecture (`charts.py` + `models.json`)

### Why Every Report Must Include Both Comparison Charts

Every multi-model Meta-bench report **must generate and embed both core comparison charts** (enforced automatically via `charts.py --verify-md`):

1. **Capability Ladder Comparison Chart (`scores-en.png` / `scores-zh.png`)**:
   - X-axis orders models from low to high along the external general capability ladder ([Artificial Analysis Intelligence Index](https://artificialanalysis.ai/models) at max effort), placing unindexed orchestrator endpoints to the right of a vertical divider; Y-axis shows individual run dots, 4-run mean bars, and the `10.0` hollow / `35.0` conventional reference lines.
   - **What it tests:** Does climbing general coding/math/reasoning leaderboards automatically translate into sound long-horizon agent meta-cognition?
2. **Release-Date Timeline Comparison Chart (`release-scores-en.png` / `release-scores-zh.png`)**:
   - X-axis maps first-announced release dates proportionally to elapsed calendar days, connecting versions within each model lineage (`Astra`, `Sol`, `Terra`, `Luna`, `Gemini 3.x / 4`, `Claude 5.5`); cross-harness studies automatically stack into shared-timeline panels so harness effects remain transparent.
   - **What it tests:** Within a given lab and lineage, are newer releases improving over time—or regressing on open-ended tasks due to aggressive closed-task convergence?

*(Optional third diagnostic chart: `--heatmap` renders `point-heatmap-{en,zh}.png`, the 12-point dialectical inversion and conflict matrix.)*

### Two-Stage Chart Rendering Pipeline (No `matplotlib`, Zero CJK Font Breakage)

- **Model Registry ([`models.json`](../models.json)):** Centralizes vendor, harness, lineage, AA Intelligence Index, and first-announced release date. Adding a new model requires only a JSON entry.
- **Stage 1 — Pure-stdlib deterministic SVG layout:** `charts.py` reads raw `responses.jsonl` + `rubric.json`, computes 0–100 scores, resolves label collisions against both dots and trajectory segments, and emits clean CJK-safe vector SVGs using zero third-party packages.
- **Stage 2 — `@2x` Retina PNG rasterization with automatic fallback:**
  1. Uses **Playwright Headless Chromium** (`device_scale_factor=2`, awaiting `document.fonts.ready`) when installed;
  2. Automatically falls back to local **Edge / Chrome headless CLI** (`--headless --force-device-scale-factor=2`) when Python `playwright` is absent; pass `--keep-svg` to retain vector `.svg` files as well.

~~~bash
# Render both mandatory charts + heatmap and verify report Markdown embeds both
python charts.py results/v4-12pt/responses.jsonl \
  --out-dir results/v4-12pt \
  --heatmap \
  --verify-md README.md README.zh.md results/v4-12pt/README.md results/v4-12pt/README.zh.md
~~~

---

## 2. Run Locally via CLI (`bench.py`)

~~~bash
python bench.py prompt
python bench.py run answer.json -- YOUR_CANDIDATE_COMMAND
python bench.py judge-packet answer.json --output judge_packet.json
python bench.py grade answer.json grades.json -- YOUR_JUDGE_COMMAND
python bench.py report grades.json
~~~

Re-export the Braintrust dataset after changing [`prompt.txt`](../prompt.txt):

~~~bash
python bench.py braintrust-dataset --output integrations/braintrust/dataset.json
~~~

---

## 3. Compare Models on Braintrust Playground

1. Upload [`integrations/braintrust/dataset.json`](../integrations/braintrust/dataset.json) and set task user prompt to `{{input}}`.
2. Configure candidate models (e.g., `gpt-6.2-astra` and `claude-fable-5-2`) and record reasoning effort.
3. Push the rubric-driven per-point judges ([`integrations/braintrust/scorers.py`](../integrations/braintrust/scorers.py), default judge `gpt-6.2-sol`, override via `META_BENCH_JUDGE_MODEL`):

   ~~~bash
   bt functions push integrations/braintrust/scorers.py
   ~~~

4. Combine the 12 raw scorer outputs (`1.0 / 0.7 / 0.35 / 0.1 / 0.0`) with their S-tier (`1.5`) and A-tier (`1.0`) weights (`weighted_sum / 15.0 * 100`) for the 0–100 report score, then run `charts.py` to generate both mandatory comparison charts.
