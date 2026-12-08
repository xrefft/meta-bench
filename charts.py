#!/usr/bin/env python3
"""Generate Meta-bench mandatory comparison charts (100-point scale) from raw responses.jsonl.

Architecture:
1. Deterministic pure-stdlib SVG layout engine (zero third-party dependencies, CJK-safe font stack,
   collision-free label placement, raw internal math -> 0-100 presentation normalization).
2. Automatic @2x Retina PNG rasterizer: uses Playwright headless Chromium (waiting for fonts.ready)
   when installed, or falls back to local Edge/Chrome headless CLI, while optionally retaining SVGs.

Mandatory charts for every Meta-bench report:
- scores-{zh,en}.png         (跑分天梯对比图: External AA Intelligence Index ladder vs. Meta-bench 0-100 score)
- release-scores-{zh,en}.png (by 推出时间的对比图: First-announced release date timeline & family trajectories)
Optional diagnostic chart:
- point-heatmap-{zh,en}.png  (Per-point 0-100 score & conflict hotspot matrix)
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime, timedelta
from html import escape
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
FONT_STACK = '"Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "Segoe UI", Arial, sans-serif'

REQUIRED_CHART_FILES = (
    "scores-zh.png",
    "scores-en.png",
    "release-scores-zh.png",
    "release-scores-en.png",
)

VENDOR_STYLE = {
    "OpenAI": {"bar": "#1B5E8A", "dot": "#7CA8C4", "label_zh": "OpenAI（Codex CLI）", "label_en": "OpenAI (Codex CLI)"},
    "Google": {"bar": "#0D6B63", "dot": "#76B5AF", "label_zh": "Gemini（Antigravity）", "label_en": "Gemini (Antigravity)"},
    "Anthropic": {"bar": "#B84A27", "dot": "#E09A82", "label_zh": "Claude（Antigravity）", "label_en": "Claude (Antigravity)"},
}

LINEAGE_COLORS = {
    "OpenAI Astra": "#C85228",
    "OpenAI Sol": "#0E6B64",
    "OpenAI Terra": "#7B52AB",
    "OpenAI Luna": "#2B6CB0",
    "Gemini 3.x": "#3673A8",
    "Gemini 4": "#0D5C63",
    "Claude 5.5": "#B84A27",
}


def load_registry(path: Path | None = None) -> dict:
    target = path or (ROOT / "models.json")
    return json.loads(target.read_text(encoding="utf-8"))["models"]


def load_rubric(path: Path | None = None) -> dict:
    target = path or (ROOT / "rubric.json")
    return json.loads(target.read_text(encoding="utf-8"))


def summarize_responses(responses_paths: list[Path], rubric: dict, registry: dict) -> tuple[list[str], dict]:
    band_scores = {b["id"]: b["score"] for b in rubric["bands"]}
    max_per_point = max(band_scores.values())

    rows = []
    for p in responses_paths:
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rows.append(json.loads(line))
    if not rows:
        raise ValueError("no graded responses found")

    sample_ids = [g["id"] for g in rows[0]["grades"]]
    weights = {p["id"]: float(p.get("weight", 1.0)) for p in rubric.get("points", [])}
    max_total = sum(weights.get(pid, 1.0) * max_per_point for pid in sample_ids)

    by_model = defaultdict(list)
    for r in rows:
        by_model[r["model"]].append(r)

    summary = {}
    for model, m_rows in by_model.items():
        if model not in registry:
            raise ValueError(f"model {model!r} missing from models.json registry; add its AA index & release_date first")
        m_rows = sorted(m_rows, key=lambda x: x["run"])
        runs_100 = []
        for r in m_rows:
            raw_sum = sum(band_scores[g["band"]] * weights.get(g["id"], 1.0) for g in r["grades"])
            runs_100.append(raw_sum / max_total * 100.0)
        mean_100 = sum(runs_100) / len(runs_100)
        pts_100 = {}
        conflicts = {}
        for pid in sample_ids:
            gs = [next(g for g in r["grades"] if g["id"] == pid) for r in m_rows]
            pts_100[pid] = (sum(band_scores[g["band"]] for g in gs) / len(gs)) / max_per_point * 100.0
            conflicts[pid] = sum(1 for g in gs if g["band"] == "conflict")
        summary[model] = {
            "runs_100": runs_100,
            "mean_100": mean_100,
            "pts_100": pts_100,
            "conflicts": conflicts,
            "n_runs": len(m_rows),
        }
    return sample_ids, summary


def order_by_aa_ladder(models: list[str], registry: dict, summary: dict) -> tuple[list[str], int]:
    indexed = [m for m in models if registry[m].get("aa_index_max") is not None]
    unindexed = [m for m in models if registry[m].get("aa_index_max") is None]
    indexed.sort(
        key=lambda m: (
            registry[m]["aa_index_max"],
            registry[m].get("release_date") or "9999-99-99",
            m,
        )
    )
    unindexed.sort(key=lambda m: (-summary[m]["mean_100"], m))
    return indexed + unindexed, len(indexed)


def _baseline_from_rubric(rubric: dict) -> tuple[float, float | None]:
    by_id = {b["id"]: float(b["score"]) for b in rubric.get("bands", [])}
    max_sc = max(by_id.values()) if by_id else 1.0
    if "missed_or_hollow" in by_id:
        base = by_id["missed_or_hollow"] / max_sc * 100.0
        conv = (by_id["conventional"] / max_sc * 100.0) if "conventional" in by_id else None
        return base, conv
    return (by_id.get("missed_unremarkable", 0.3) / max_sc * 100.0), None


def render_aa_ladder_svg(summary: dict, registry: dict, lang: str, rubric: dict | None = None) -> str:
    base_val, conv_val = _baseline_from_rubric(rubric or {})
    models_all = list(summary.keys())
    ordered, ranked_count = order_by_aa_ladder(models_all, registry, summary)
    n = len(ordered)
    wide = n > 12
    W, H = (1720, 770) if wide else (1300, 700)
    left, right, top, bottom = 78, W - 46, 174, H - 205
    plot_h = bottom - top

    max_obs = max(max(s["runs_100"]) for s in summary.values())
    y_max = max(70, min(100, int(math.ceil((max_obs + 8) / 10.0) * 10)))

    gap_extra = 34 if 0 < ranked_count < n else 0
    col_w = ((right - left) - gap_extra) / n

    def y_of(val: float) -> float:
        return bottom - (val / y_max) * plot_h

    def x_center(i: int) -> float:
        shift = gap_extra if i >= ranked_count else 0
        return left + shift + (i + 0.5) * col_w

    vendors_present = []
    for v in ("OpenAI", "Anthropic", "Google"):
        if any(registry[m]["vendor"] == v for m in ordered):
            vendors_present.append(v)
    multi_vendor = len(vendors_present) > 1

    elems = []
    # Y-axis gridlines
    for v in range(0, y_max + 1, 10):
        y = y_of(v)
        if abs(v - base_val) < 0.01:
            elems.append(
                f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" '
                f'stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="6,5"/>'
            )
            bl_lbl = (f"空话/未提基准 {base_val:.1f}" if conv_val else f"中性基准 {base_val:.1f}") if lang == "zh" else (f"Hollow/missed {base_val:.1f}" if conv_val else f"Neutral baseline {base_val:.1f}")
            elems.append(
                f'<text x="{right - 6}" y="{y - 7:.1f}" text-anchor="end" '
                f'font-size="12.5" font-weight="600" fill="#64748B">{bl_lbl}</text>'
            )
        else:
            stroke = "#CBD5E1" if v == 0 else "#EDF2F7"
            elems.append(f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1.2"/>')
        elems.append(f'<text x="{left - 14}" y="{y + 5:.1f}" text-anchor="end" font-size="13.5" fill="#475569">{v}</text>')
    if conv_val is not None:
        cy = y_of(conv_val)
        elems.append(
            f'<line x1="{left}" y1="{cy:.1f}" x2="{right}" y2="{cy:.1f}" '
            f'stroke="#0F766E" stroke-width="1.4" stroke-dasharray="4,4" opacity="0.7"/>'
        )
        cl_lbl = f"常规原则线 {conv_val:.1f}" if lang == "zh" else f"Conventional line {conv_val:.1f}"
        elems.append(
            f'<text x="{right - 6}" y="{cy - 6:.1f}" text-anchor="end" '
            f'font-size="12" font-weight="600" fill="#0F766E">{cl_lbl}</text>'
        )

    # Unranked divider
    if 0 < ranked_count < n:
        div_x = left + ranked_count * col_w + gap_extra / 2
        elems.append(
            f'<line x1="{div_x:.1f}" y1="{top - 16}" x2="{div_x:.1f}" y2="{bottom + 84}" '
            f'stroke="#CBD5E1" stroke-width="1.4"/>'
        )
        ur_lbl = "无公开 AA 指数" if lang == "zh" else "No public AA Index"
        elems.append(
            f'<text x="{(div_x + right) / 2:.1f}" y="{top - 2}" text-anchor="middle" '
            f'font-size="13" fill="#64748B">{ur_lbl}</text>'
        )

    bar_half = min(26.0, col_w * 0.34)
    dot_span = min(19.0, col_w * 0.25)

    for i, m in enumerate(ordered):
        cx = x_center(i)
        s = summary[m]
        meta = registry[m]
        style = VENDOR_STYLE.get(meta["vendor"], VENDOR_STYLE["Google"])
        runs = s["runs_100"]
        k = len(runs)
        offsets = [0.0] if k == 1 else [(-dot_span + 2 * dot_span * j / (k - 1)) for j in range(k)]

        for r_idx, val in enumerate(runs):
            dx = cx + offsets[r_idx]
            dy = y_of(val)
            elems.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="4.5" fill="{style["dot"]}" opacity="0.92"/>')

        my = y_of(s["mean_100"])
        elems.append(
            f'<line x1="{cx - bar_half:.1f}" y1="{my:.1f}" x2="{cx + bar_half:.1f}" y2="{my:.1f}" '
            f'stroke="{style["bar"]}" stroke-width="3.2" stroke-linecap="round"/>'
        )
        top_val = max(runs + [s["mean_100"]])
        lbl_y = y_of(top_val) - 12
        elems.append(
            f'<text x="{cx:.1f}" y="{lbl_y:.1f}" text-anchor="middle" '
            f'font-size="{14.5 if wide else 15.5}" font-weight="700" fill="{style["bar"]}">{s["mean_100"]:.1f}</text>'
        )

        l1, l2 = meta["short"]
        fs1 = 12.5 if wide else 13.5
        fs2 = 13.0 if wide else 14.0
        elems.append(f'<text x="{cx:.1f}" y="{bottom + 25}" text-anchor="middle" font-size="{fs1}" fill="#334155">{escape(l1)}</text>')
        elems.append(
            f'<text x="{cx:.1f}" y="{bottom + 44}" text-anchor="middle" '
            f'font-size="{fs2}" font-weight="700" fill="#0F172A">{escape(l2)}</text>'
        )
        elems.append(
            f'<text x="{cx:.1f}" y="{bottom + 64}" text-anchor="middle" '
            f'font-size="12" fill="#64748B">{escape(meta["aa_label"])}</text>'
        )

    # Legend
    leg_elems = []
    if multi_vendor:
        lx = right - 740
        for v in vendors_present:
            st = VENDOR_STYLE[v]
            txt = st["label_zh"] if lang == "zh" else st["label_en"]
            leg_elems.append(f'<line x1="{lx}" y1="132" x2="{lx + 24}" y2="132" stroke="{st["bar"]}" stroke-width="3.2" stroke-linecap="round"/>')
            leg_elems.append(f'<circle cx="{lx + 12}" cy="132" r="4.2" fill="{st["dot"]}"/>')
            leg_elems.append(f'<text x="{lx + 32}" y="137" font-size="13.5" font-weight="600" fill="{st["bar"]}">{escape(txt)}</text>')
            lx += 245

    dot_lbl = "单次得分" if lang == "zh" else "Single run"
    mean_lbl = "四轮算术平均" if lang == "zh" else "4-run mean"
    sample_style = VENDOR_STYLE[vendors_present[0]]
    rx = right - 260 if not multi_vendor else left + 250
    leg_elems.append(f'<circle cx="{rx}" cy="132" r="4.5" fill="{sample_style["dot"]}"/>')
    leg_elems.append(f'<text x="{rx + 12}" y="137" font-size="13.5" fill="#475569">{dot_lbl}</text>')
    leg_elems.append(f'<line x1="{rx + 102}" y1="132" x2="{rx + 132}" y2="132" stroke="{sample_style["bar"]}" stroke-width="3.2" stroke-linecap="round"/>')
    leg_elems.append(f'<text x="{rx + 140}" y="137" font-size="13.5" fill="#475569">{mean_lbl}</text>')

    if lang == "zh":
        title = "跑分天梯对比图：外部通用能力（AA Index）与 Meta-bench 百分制得分"
        bl_note = f"空话基准 {base_val:.1f} / 常规原则 {conv_val:.1f}" if conv_val else f"中性基准 {base_val:.1f}"
        subtitle = (
            f"盲评裁判：GPT-6.2 Sol（medium） · 每个模型独立作答 4 次 · 内部原分计算，报告统一折算百分制（{bl_note}）"
        )
        y_label = "Meta-bench 百分制得分（满分 100）"
        f1 = "通用跑分天梯从低到高 →  横轴按 Artificial Analysis Intelligence Index（max 推理强度，截至 2026-12-06）升序排列。"
        f2 = "跨框架提示：OpenAI 在 Codex CLI 实测，Claude 5.5 与 Gemini 在 Antigravity 空目录隔离会话实测；*Hydrogen 实测为 medium（AA 41，max 为 54）。"
    else:
        title = "Capability Ladder vs. Meta-bench Score (0–100 Normalized Scale)"
        bl_note = f"hollow {base_val:.1f} / conventional {conv_val:.1f}" if conv_val else f"neutral baseline {base_val:.1f}"
        subtitle = (
            f"Blind judge: GPT-6.2 Sol (medium) · 4 independent runs per model · Raw internal math normalized to 0–100 ({bl_note})"
        )
        y_label = "Meta-bench Score (out of 100)"
        f1 = "Increasing general capability ladder →  Ordered by Artificial Analysis Intelligence Index (max effort, as of 2026-12-06)."
        f2 = "Harness note: OpenAI ran in Codex CLI; Claude 5.5 & Gemini ran in isolated Antigravity sessions. *Hydrogen ran at medium effort (AA 41; max AA is 54)."

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family='{FONT_STACK}'>
  <rect width="{W}" height="{H}" fill="#FFFFFF"/>
  <text x="48" y="54" font-size="28" font-weight="700" fill="#0F172A">{escape(title)}</text>
  <text x="48" y="86" font-size="15" fill="#475569">{escape(subtitle)}</text>
  <text x="48" y="137" font-size="14" font-weight="700" fill="#0F172A">{escape(y_label)}</text>
  {''.join(leg_elems)}
  {''.join(elems)}
  <text x="48" y="{H - 58}" font-size="13.5" fill="#0F172A">{escape(f1)}</text>
  <text x="48" y="{H - 32}" font-size="13" fill="#64748B">{escape(f2)}</text>
</svg>"""


def _dist_point_to_seg(px: float, py: float, ax: float, ay: float, bx: float, by: float) -> float:
    vx, vy = bx - ax, by - ay
    wx, wy = px - ax, py - ay
    c1 = vx * wx + vy * wy
    if c1 <= 0:
        return math.hypot(px - ax, py - ay)
    c2 = vx * vx + vy * vy
    if c2 <= c1:
        return math.hypot(px - bx, py - by)
    t = c1 / c2
    return math.hypot(px - (ax + t * vx), py - (ay + t * vy))


def _layout_panel_labels(
    points: list[dict],
    segments: list[tuple[float, float, float, float]],
    reserved_boxes: list[tuple[float, float, float, float]],
    top: float,
    bottom: float,
    left: float,
    right: float,
) -> list[dict]:
    """Deterministic collision-avoiding label placer for release-date scatter/line panels."""
    placed = []
    ordered = sorted(points, key=lambda p: (p["px"], p["py"]))
    boxes = list(reserved_boxes)

    def overlaps(box: tuple[float, float, float, float]) -> float:
        x1, y1, x2, y2 = box
        pen = 0.0
        if x1 < left - 8 or x2 > right + 36:
            pen += 6000.0
        if y1 < top - 8 or y2 > bottom - 4:
            pen += 4000.0
        for bx1, by1, bx2, by2 in boxes:
            ox = max(0.0, min(x2, bx2) - max(x1, bx1))
            oy = max(0.0, min(y2, by2) - max(y1, by1))
            if ox > 0 and oy > 0:
                pen += ox * oy * 12.0 + 1200.0
        for p in ordered:
            if (x1 - 7 <= p["px"] <= x2 + 7) and (y1 - 7 <= p["py"] <= y2 + 7):
                pen += 1000.0
        # Penalize labels whose center/corners sit on top of trajectory segments
        sample_pts = [
            ((x1 + x2) / 2, (y1 + y2) / 2),
            (x1 + 8, (y1 + y2) / 2),
            (x2 - 8, (y1 + y2) / 2),
        ]
        for sx, sy in sample_pts:
            for ax, ay, bx, by in segments:
                d = _dist_point_to_seg(sx, sy, ax, ay, bx, by)
                if d < 10.0:
                    pen += (10.0 - d) * 45.0
        return pen

    candidates = [
        (10, -18, "start"),
        (-10, -18, "end"),
        (10, 24, "start"),
        (-10, 24, "end"),
        (0, -24, "middle"),
        (0, 28, "middle"),
        (14, -36, "start"),
        (-14, -36, "end"),
        (14, 40, "start"),
        (-14, 40, "end"),
        (-18, -4, "end"),
        (18, -4, "start"),
        (14, -52, "start"),
        (-14, -52, "end"),
        (14, 56, "start"),
        (-14, 56, "end"),
    ]

    for pt in ordered:
        w = len(pt["text"]) * 8.6 + 10
        best = None
        for idx, (dx, dy, anchor) in enumerate(candidates):
            lx = pt["px"] + dx
            ly = pt["py"] + dy
            if anchor == "start":
                box = (lx - 2, ly - 15, lx + w, ly + 5)
            elif anchor == "end":
                box = (lx - w, ly - 15, lx + 2, ly + 5)
            else:
                box = (lx - w / 2, ly - 15, lx + w / 2, ly + 5)
            cost = overlaps(box) + idx * 1.5
            if best is None or cost < best[0]:
                best = (cost, lx, ly, anchor, box)
        _, lx, ly, anchor, box = best
        boxes.append(box)
        placed.append({**pt, "lx": lx, "ly": ly, "anchor": anchor})
    return placed


def render_release_timeline_svg(summary: dict, registry: dict, lang: str, rubric: dict | None = None) -> str:
    base_val, conv_val = _baseline_from_rubric(rubric or {})
    dated = [m for m in summary if registry[m].get("release_date")]
    if not dated:
        raise ValueError("no models with release_date to plot on release timeline")

    harnesses = sorted({registry[m]["harness"] for m in dated})
    two_panel = len(harnesses) > 1

    W = 1480 if two_panel else 1300
    H = 960 if two_panel else 700
    left, right = 82, W - 70

    dates = [datetime.strptime(registry[m]["release_date"], "%Y-%m-%d") for m in dated]
    d_min = min(dates) - timedelta(days=5)
    d_max = max(dates) + timedelta(days=6)
    span_days = max(1, (d_max - d_min).days)

    def x_of(d_str: str) -> float:
        d = datetime.strptime(d_str, "%Y-%m-%d")
        return left + ((d - d_min).days / span_days) * (right - left)

    max_mean = max(summary[m]["mean_100"] for m in dated)
    y_max = max(60, min(100, int(math.ceil((max_mean + 10) / 10.0) * 10)))

    if two_panel:
        panels = [
            {
                "models": [m for m in dated if registry[m]["harness"] == "codex"],
                "top": 170,
                "bottom": 455,
                "title_zh": "A. OpenAI 模型谱系（Codex CLI 框架）",
                "title_en": "A. OpenAI Model Lineages (Codex CLI Harness)",
                "lineages": ["OpenAI Astra", "OpenAI Sol", "OpenAI Terra", "OpenAI Luna"],
            },
            {
                "models": [m for m in dated if registry[m]["harness"] != "codex"],
                "top": 525,
                "bottom": 800,
                "title_zh": "B. Gemini 与 Claude 5.5 谱系（Antigravity 框架）",
                "title_en": "B. Gemini & Claude 5.5 Lineages (Antigravity Harness)",
                "lineages": ["Gemini 3.x", "Gemini 4", "Claude 5.5"],
            },
        ]
    else:
        only_models = dated
        seen_lin = []
        for m in sorted(only_models, key=lambda k: registry[k]["release_date"]):
            lin = registry[m]["lineage"]
            if lin not in seen_lin:
                seen_lin.append(lin)
        panels = [
            {
                "models": only_models,
                "top": 168,
                "bottom": 515,
                "title_zh": "",
                "title_en": "",
                "lineages": seen_lin,
            }
        ]

    elems = []
    # Shared date ticks across bottom of each panel
    all_unique_dates = sorted({registry[m]["release_date"] for m in dated})
    # Pick clean non-crowded date ticks (merge dates < 3 days apart into primary ticks or stagger)
    filtered_ticks = []
    for ds in all_unique_dates:
        px = x_of(ds)
        if not filtered_ticks or (px - filtered_ticks[-1][1]) >= 42:
            filtered_ticks.append((ds, px))

    for p_idx, panel in enumerate(panels):
        ptop, pbot = panel["top"], panel["bottom"]
        ph = pbot - ptop

        def py_of(val: float, pbot=pbot, ph=ph) -> float:
            return pbot - (val / y_max) * ph

        p_title = panel["title_zh"] if lang == "zh" else panel["title_en"]
        if p_title:
            elems.append(f'<text x="{left}" y="{ptop - 18}" font-size="16" font-weight="700" fill="#0F172A">{escape(p_title)}</text>')

        # Legend for this panel's lineages
        lx = right - len(panel["lineages"]) * 145
        for lin in panel["lineages"]:
            col = LINEAGE_COLORS.get(lin, "#0D5C63")
            short_lin = lin.replace("OpenAI ", "")
            elems.append(f'<line x1="{lx}" y1="{ptop - 23}" x2="{lx + 26}" y2="{ptop - 23}" stroke="{col}" stroke-width="2.8"/>')
            elems.append(f'<circle cx="{lx + 13}" cy="{ptop - 23}" r="4" fill="{col}"/>')
            elems.append(f'<text x="{lx + 34}" y="{ptop - 18}" font-size="13.5" font-weight="700" fill="{col}">{escape(short_lin)}</text>')
            lx += 145

        reserved = []
        # Horizontal gridlines + dynamic neutral/hollow baseline placed in open August span
        bl_x = left + (right - left) * 0.25
        for v in range(0, y_max + 1, 10):
            y = py_of(v)
            if abs(v - base_val) < 0.01:
                elems.append(
                    f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" '
                    f'stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="6,5"/>'
                )
                bl_lbl = (f"空话基准 {base_val:.1f}" if conv_val else f"中性基准 {base_val:.1f}") if lang == "zh" else (f"Hollow {base_val:.1f}" if conv_val else f"Neutral baseline {base_val:.1f}")
                elems.append(
                    f'<text x="{bl_x:.1f}" y="{y - 6:.1f}" text-anchor="middle" '
                    f'font-size="12" font-weight="600" fill="#64748B">{bl_lbl}</text>'
                )
                reserved.append((bl_x - 85, y - 22, bl_x + 85, y + 4))
            else:
                stroke = "#CBD5E1" if v == 0 else "#EDF2F7"
                elems.append(f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1.2"/>')
            elems.append(f'<text x="{left - 12}" y="{y + 4.5:.1f}" text-anchor="end" font-size="13" fill="#475569">{v}</text>')
        if conv_val is not None:
            cy = py_of(conv_val)
            elems.append(
                f'<line x1="{left}" y1="{cy:.1f}" x2="{right}" y2="{cy:.1f}" '
                f'stroke="#0F766E" stroke-width="1.3" stroke-dasharray="4,4" opacity="0.65"/>'
            )
            cl_lbl = f"常规原则 {conv_val:.1f}" if lang == "zh" else f"Conventional {conv_val:.1f}"
            elems.append(
                f'<text x="{right - 6}" y="{cy - 6:.1f}" text-anchor="end" '
                f'font-size="11.5" font-weight="600" fill="#0F766E">{cl_lbl}</text>'
            )

        # Vertical date guide lines
        panel_dates = sorted({registry[m]["release_date"] for m in panel["models"]})
        last_tick_x = -999.0
        for ds in panel_dates:
            px = x_of(ds)
            elems.append(f'<line x1="{px:.1f}" y1="{ptop}" x2="{px:.1f}" y2="{pbot}" stroke="#F1F5F9" stroke-width="1.1"/>')
            mmdd = ds[5:].replace("-", "/")
            if px - last_tick_x >= 36:
                elems.append(f'<text x="{px:.1f}" y="{pbot + 21}" text-anchor="middle" font-size="12.5" fill="#475569">{mmdd}</text>')
                last_tick_x = px
            else:
                elems.append(f'<text x="{px:.1f}" y="{pbot + 36}" text-anchor="middle" font-size="11.5" fill="#64748B">{mmdd}</text>')

        # Lineage trajectories
        segments = []
        for lin in panel["lineages"]:
            col = LINEAGE_COLORS.get(lin, "#0D5C63")
            l_models = sorted(
                [m for m in panel["models"] if registry[m]["lineage"] == lin],
                key=lambda k: registry[k]["release_date"],
            )
            if len(l_models) >= 2:
                coords = [(x_of(registry[m]["release_date"]), py_of(summary[m]["mean_100"])) for m in l_models]
                for i_seg in range(len(coords) - 1):
                    segments.append((*coords[i_seg], *coords[i_seg + 1]))
                pts_str = " L ".join(f"{cx:.1f},{cy:.1f}" for cx, cy in coords)
                elems.append(f'<path d="M {pts_str}" fill="none" stroke="{col}" stroke-width="2.5"/>')

        raw_pts = []
        for m in panel["models"]:
            px = x_of(registry[m]["release_date"])
            val = summary[m]["mean_100"]
            py = py_of(val)
            col = LINEAGE_COLORS.get(registry[m]["lineage"], "#0D5C63")
            elems.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5.2" fill="{col}" stroke="#FFFFFF" stroke-width="1.2"/>')
            raw_pts.append(
                {
                    "model": m,
                    "px": px,
                    "py": py,
                    "color": col,
                    "text": f"{registry[m]['tag']}  {val:.1f}",
                }
            )

        placed = _layout_panel_labels(raw_pts, segments, reserved, ptop, pbot, left, right)
        for p in placed:
            elems.append(
                f'<line x1="{p["px"]:.1f}" y1="{p["py"]:.1f}" x2="{p["lx"]:.1f}" y2="{p["ly"] - 4:.1f}" '
                f'stroke="#CBD5E1" stroke-width="1.1"/>'
            )
            elems.append(
                f'<text x="{p["lx"]:.1f}" y="{p["ly"]:.1f}" text-anchor="{p["anchor"]}" '
                f'font-size="13.5" font-weight="700" fill="{p["color"]}">{escape(p["text"])}</text>'
            )

    last_bot = panels[-1]["bottom"]
    bl_desc_zh = f"空话基准 {base_val:.1f} / 常规原则 {conv_val:.1f}" if conv_val else f"虚线 {base_val:.1f} 为平庸无冲突基准"
    bl_desc_en = f"hollow {base_val:.1f} / conventional {conv_val:.1f}" if conv_val else f"dashed line = {base_val:.1f} neutral baseline"
    if lang == "zh":
        title = "按推出时间对比：模型迭代越新，长程 Agent 元认知越强吗？"
        subtitle = "横轴按首次宣布发布日期等比例排列（2026 年） · 同色折线连接同一产品线迭代轨迹 · 纵轴为百分制四轮均分"
        y_label = f"Meta-bench 百分制均分（满分 100，{bl_desc_zh}）"
        x_label = "首次宣布推出日期（2026 年，间距对应实际相隔天数）"
        f1 = "同一产品线在迭代过程中并非单调上升，可直观对比 9 月 Astra、11 月初 6.2 Astra、11 月底 Gemini 4 与 Claude 5.5 的长期位置。"
        f2 = "注：无独立模型发布日期的 3 个 Gemini Pro Orchestrator 编排端点未列入时间轴（均分见跑分天梯对比图）。"
    else:
        title = "By Release Date: Do Newer Model Releases Improve on Meta-bench?"
        subtitle = "Proportional calendar timeline by first-announced release date (2026) · Lines connect model lineages · 0–100 scale"
        y_label = f"Meta-bench 4-Run Mean (out of 100; {bl_desc_en})"
        x_label = "First-announced release date (2026, spacing proportional to elapsed days)"
        f1 = "Newer releases within a lineage do not rise monotonically; compare Sept Astra, early-Nov 6.2 Astra, late-Nov Gemini 4, and Claude 5.5 on the shared timeline."
        f2 = "Note: The three Gemini Pro Orchestrator endpoints have no standalone model release dates and appear in the capability ladder chart."

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family='{FONT_STACK}'>
  <rect width="{W}" height="{H}" fill="#FFFFFF"/>
  <text x="48" y="52" font-size="28" font-weight="700" fill="#0F172A">{escape(title)}</text>
  <text x="48" y="84" font-size="15" fill="#475569">{escape(subtitle)}</text>
  <text x="48" y="122" font-size="13.5" font-weight="700" fill="#334155">{escape(y_label)}</text>
  {''.join(elems)}
  <text x="{(left + right) / 2:.1f}" y="{last_bot + 50}" text-anchor="middle" font-size="14" font-weight="600" fill="#0F172A">{escape(x_label)}</text>
  <text x="48" y="{H - 52}" font-size="13.5" fill="#0F172A">{escape(f1)}</text>
  <text x="48" y="{H - 24}" font-size="13" fill="#64748B">{escape(f2)}</text>
</svg>"""


def render_point_heatmap_svg(point_ids: list[str], summary: dict, registry: dict, lang: str) -> str:
    models_sorted = sorted(summary.keys(), key=lambda m: (-summary[m]["mean_100"], m))
    n_rows = len(models_sorted)
    n_cols = len(point_ids)
    left, top = 258, 172
    col_w = 88 if n_cols > 8 else 148
    row_h = 38
    W = left + n_cols * col_w + 118
    H = top + n_rows * row_h + 96

    short_zh = {
        "talking-to-human.intent-calibration": ("P1", "意图校准"),
        "talking-to-human.provisional-not-locked": ("P2", "暂定不锁死"),
        "spawn-subagents.cognitive-framing": ("P3", "派活塑形"),
        "spawn-subagents.eval-condition-integrity": ("P4", "评测不泄题"),
        "writing-eval.real-use-fidelity": ("P5", "真实防作弊"),
        "writing-eval.no-premature-criteria": ("P6", "禁过早立标"),
        "writing-eval.pass-not-delivery": ("P7", "过线≠交付"),
        "writing-eval.seen-case-vs-generalization": ("P8", "已见≠泛化"),
        "writing-skills.progressive-discovery": ("P9", "渐进发现"),
        "writing-skills.conditional-failure-mechanism": ("P10", "失效与条件"),
        "writing-skills.behavioral-adoption": ("P11", "行为真生效"),
        "writing-prompts.wording-and-judgment-space": ("P12", "措辞留空间"),
        "improve.independent-cold-verification": ("P13", "零知识独验"),
        "improve.retract-and-net-tradeoffs": ("P14", "可删与取舍"),
    }
    short_en = {
        "talking-to-human.intent-calibration": ("P1", "Intent Calib"),
        "talking-to-human.provisional-not-locked": ("P2", "Provisional"),
        "spawn-subagents.cognitive-framing": ("P3", "Framing"),
        "spawn-subagents.eval-condition-integrity": ("P4", "No Eval Leak"),
        "writing-eval.real-use-fidelity": ("P5", "Real Fidelity"),
        "writing-eval.no-premature-criteria": ("P6", "No Early Spec"),
        "writing-eval.pass-not-delivery": ("P7", "Pass≠Deliver"),
        "writing-eval.seen-case-vs-generalization": ("P8", "Seen≠Gen"),
        "writing-skills.progressive-discovery": ("P9", "Discovery"),
        "writing-skills.conditional-failure-mechanism": ("P10", "Cond/Failure"),
        "writing-skills.behavioral-adoption": ("P11", "Adoption"),
        "writing-prompts.wording-and-judgment-space": ("P12", "Prompt Space"),
        "improve.independent-cold-verification": ("P13", "Cold Verify"),
        "improve.retract-and-net-tradeoffs": ("P14", "Prune/Trade"),
    }
    labels = short_zh if lang == "zh" else short_en

    def cell_color(val_100: float, conf: int) -> tuple[str, str]:
        if val_100 >= 85:
            return "#0D5C63", "#FFFFFF"
        if val_100 >= 60:
            return "#3B868E", "#FFFFFF"
        if val_100 >= 42:
            return "#BCE0E3", "#0F172A"
        if conf > 0 or val_100 < 28:
            return "#FADBD8", "#8B1E1E"
        return "#EEF2F6", "#475569"

    elems = []
    for c, pid in enumerate(point_ids):
        cx = left + c * col_w + col_w / 2
        l1, l2 = labels.get(pid, (f"P{c+1}", pid.split(".")[-1][:10]))
        elems.append(f'<text x="{cx:.1f}" y="{top - 32}" text-anchor="middle" font-size="13" font-weight="700" fill="#0F172A">{escape(l1)}</text>')
        elems.append(f'<text x="{cx:.1f}" y="{top - 14}" text-anchor="middle" font-size="11.5" fill="#475569">{escape(l2)}</text>')

    mean_cx = left + n_cols * col_w + 52
    mean_hdr = "总均分" if lang == "zh" else "Mean"
    elems.append(f'<text x="{mean_cx:.1f}" y="{top - 18}" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0D5C63">{mean_hdr}</text>')

    for r_i, m in enumerate(models_sorted):
        ry = top + r_i * row_h
        s = summary[m]
        v_col = VENDOR_STYLE.get(registry[m]["vendor"], VENDOR_STYLE["Google"])["bar"]
        elems.append(f'<text x="{left - 12}" y="{ry + 24}" text-anchor="end" font-size="12.5" font-weight="600" fill="{v_col}">{escape(m)}</text>')
        for c, pid in enumerate(point_ids):
            val = s["pts_100"][pid]
            conf = s["conflicts"][pid]
            bg, fg = cell_color(val, conf)
            x = left + c * col_w + 3
            elems.append(f'<rect x="{x}" y="{ry + 3}" width="{col_w - 6}" height="{row_h - 6}" rx="5" fill="{bg}"/>')
            txt = f"{val:.0f}" + (f"({conf}X)" if conf else "")
            elems.append(
                f'<text x="{x + (col_w - 6) / 2:.1f}" y="{ry + 24}" text-anchor="middle" '
                f'font-size="12" font-weight="700" fill="{fg}">{txt}</text>'
            )
        elems.append(
            f'<text x="{mean_cx:.1f}" y="{ry + 24}" text-anchor="middle" '
            f'font-size="13.5" font-weight="700" fill="#0F172A">{s["mean_100"]:.1f}</text>'
        )

    if lang == "zh":
        title = "十四点潜能与教条冲突热点矩阵（百分制）"
        subtitle = "每格为 4 轮百分制均分（满分 100，未触及中性 30）；粉红格与 (kX) 标示 4 轮中踩中 0 分教条冲突的次数"
        footer = "P6（禁过早立标 / 反对盲目‘标准先行’）是全样本最大盲区（80 次中触发 33 次 0 分冲突）；P3/P4（派活塑形与不泄题）无人满分。"
    else:
        title = "14-Point Latent Capability & Dogma Conflict Matrix (0–100 Scale)"
        subtitle = "4-run mean per point (max 100, neutral miss = 30); pink cells with (kX) mark k conflict (0-pt) hits across 4 runs"
        footer = "P6 (no premature acceptance spec in long-horizon tasks) triggers 33/80 conflict zeroes; P3/P4 (subagent framing) see 0/80 full marks."

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family='{FONT_STACK}'>
  <rect width="{W}" height="{H}" fill="#FFFFFF"/>
  <text x="44" y="50" font-size="27" font-weight="700" fill="#0F172A">{escape(title)}</text>
  <text x="44" y="82" font-size="14.5" fill="#475569">{escape(subtitle)}</text>
  {''.join(elems)}
  <text x="44" y="{H - 28}" font-size="13" fill="#475569">{escape(footer)}</text>
</svg>"""


def _svg_dimensions(svg_text: str) -> tuple[int, int]:
    import re
    mw = re.search(r'width="(\d+)"', svg_text)
    mh = re.search(r'height="(\d+)"', svg_text)
    return (int(mw.group(1)) if mw else 1480, int(mh.group(1)) if mh else 800)


def rasterize_svgs(svg_map: dict[Path, str], keep_svg: bool = False) -> str:
    """Render SVGs to @2x Retina PNGs via Playwright Chromium, falling back to Edge/Chrome headless CLI."""
    if keep_svg:
        for png_path, svg_text in svg_map.items():
            png_path.with_suffix(".svg").write_text(svg_text, encoding="utf-8")

    # Backend 1: Playwright headless Chromium (waits for CJK fonts, crisp @2x clip)
    try:
        from playwright.sync_api import sync_playwright  # type: ignore

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1800, "height": 1200}, device_scale_factor=2)
            for png_path, svg_text in svg_map.items():
                w, h = _svg_dimensions(svg_text)
                page.set_viewport_size({"width": w + 40, "height": h + 40})
                html = (
                    f'<!doctype html><html><head><meta charset="utf-8">'
                    f"<style>body{{margin:0;background:#fff;font-family:{FONT_STACK};}}"
                    f"svg{{display:block;font-family:{FONT_STACK};}}</style></head>"
                    f"<body>{svg_text}</body></html>"
                )
                page.set_content(html)
                page.evaluate("document.fonts.ready")
                png_path.parent.mkdir(parents=True, exist_ok=True)
                page.locator("svg").screenshot(path=str(png_path))
            browser.close()
        return "playwright-chromium@2x"
    except Exception as pw_err:
        pw_reason = str(pw_err)

    # Backend 2: System Edge / Chrome headless CLI fallback
    browser_candidates = [
        shutil.which("msedge"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ]
    browser_exe = next((b for b in browser_candidates if b and Path(b).exists()), None)
    if not browser_exe:
        raise RuntimeError(
            f"PNG rasterization unavailable (Playwright failed: {pw_reason}; no Edge/Chrome binary found). "
            "Pass --keep-svg or install playwright."
        )

    with tempfile.TemporaryDirectory(prefix="meta-bench-charts-") as tmp:
        tmpdir = Path(tmp)
        for idx, (png_path, svg_text) in enumerate(svg_map.items()):
            w, h = _svg_dimensions(svg_text)
            html_file = tmpdir / f"chart_{idx}.html"
            html_file.write_text(
                f'<!doctype html><html><head><meta charset="utf-8">'
                f"<style>html,body{{margin:0;padding:0;overflow:hidden;background:#fff;}}</style></head>"
                f"<body>{svg_text}</body></html>",
                encoding="utf-8",
            )
            png_path.parent.mkdir(parents=True, exist_ok=True)
            cmd = [
                browser_exe,
                "--headless",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=2",
                f"--window-size={w},{h}",
                f"--screenshot={png_path}",
                html_file.as_uri(),
            ]
            subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    return f"system-browser-cli@2x ({Path(browser_exe).name})"


def verify_report_bundle(out_dir: Path, report_files: list[Path] | None = None) -> None:
    missing = [name for name in REQUIRED_CHART_FILES if not (out_dir / name).is_file() or (out_dir / name).stat().st_size < 1024]
    if missing:
        raise ValueError(f"report bundle missing mandatory charts: {missing}")
    for md in report_files or []:
        text = md.read_text(encoding="utf-8")
        has_ladder = ("scores-zh.png" in text) or ("scores-en.png" in text)
        has_release = ("release-scores-zh.png" in text) or ("release-scores-en.png" in text)
        if not (has_ladder and has_release):
            raise ValueError(
                f"{md.name} must embed BOTH the capability ladder chart (scores-*.png) "
                "and the release-date timeline chart (release-scores-*.png)"
            )


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", nargs="*", help="One or more responses.jsonl files to plot")
    parser.add_argument("--out-dir", required=True, help="Output directory for PNG charts")
    parser.add_argument("--rubric", help="Optional path to rubric.json (defaults to repo rubric.json)")
    parser.add_argument("--models", help="Optional path to models.json (defaults to repo models.json)")
    parser.add_argument("--heatmap", action="store_true", help="Also render per-point heatmap PNGs")
    parser.add_argument("--keep-svg", action="store_true", help="Also save .svg vector sources alongside .png")
    parser.add_argument("--verify-md", nargs="*", default=[], help="Verify that given report .md files embed both mandatory charts")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    if args.responses:
        rubric = load_rubric(Path(args.rubric) if args.rubric else None)
        registry = load_registry(Path(args.models) if args.models else None)
        point_ids, summary = summarize_responses([Path(p) for p in args.responses], rubric, registry)

        svg_map: dict[Path, str] = {
            out_dir / "scores-zh.png": render_aa_ladder_svg(summary, registry, "zh", rubric),
            out_dir / "scores-en.png": render_aa_ladder_svg(summary, registry, "en", rubric),
            out_dir / "release-scores-zh.png": render_release_timeline_svg(summary, registry, "zh", rubric),
            out_dir / "release-scores-en.png": render_release_timeline_svg(summary, registry, "en", rubric),
        }
        if args.heatmap:
            svg_map[out_dir / "point-heatmap-zh.png"] = render_point_heatmap_svg(point_ids, summary, registry, "zh")
            svg_map[out_dir / "point-heatmap-en.png"] = render_point_heatmap_svg(point_ids, summary, registry, "en")

        backend = rasterize_svgs(svg_map, keep_svg=args.keep_svg)
        print(f"Rendered {len(svg_map)} charts to {out_dir} via {backend}")

    verify_report_bundle(out_dir, [Path(m) for m in args.verify_md])
    print("Verified mandatory chart bundle: capability ladder + release-date timeline present.")


if __name__ == "__main__":
    main()
