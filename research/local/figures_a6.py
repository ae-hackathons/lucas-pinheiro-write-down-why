"""Figures for the write-up and video (static PNG + SVG in figures/). Reads whatever complete seeds exist; safe to rerun.
Palette: dataviz reference categorical slots (validated: CVD/normal-vision PASS; contrast WARN -> every line is direct-labelled)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import DATA, HERE, load_jsonl
from wed5 import ANNOTATED
import analyze_a5 as A
import svgchart as sc

OUT = os.path.join(HERE, "figures"); os.makedirs(OUT, exist_ok=True)

def lines(path, title, subtitle, xs, series, ys, ylo, yhi, xlabel="", bands=None, w=960, h=540):
    """svgchart.lines with two layout fixes: end labels are spread so they never overlap,
    and the legend sits in one row under the plot instead of beside the line ends."""
    L, R, T, B = 70, 190, 80, 95 if w >= 900 else 115
    pw, ph = w - L - R, h - T - B
    out = sc._frame(w, h, title, subtitle)
    Y = lambda v: T + ph - ph * (v - ylo) / (yhi - ylo)
    X = lambda i: L + pw * i / (len(xs) - 1)
    for k in range(6):
        yv = ylo + (yhi - ylo) * k / 5
        out.append(f'<line x1="{L}" x2="{L+pw}" y1="{Y(yv)}" y2="{Y(yv)}" stroke="{sc.GRID}"/>')
        out.append(f'<text x="{L-8}" y="{Y(yv)+4}" font-size="12" text-anchor="end" fill="{sc.TXT2}">{yv:+.1f}</text>')
    if ylo < 0 < yhi:
        out.append(f'<line x1="{L}" x2="{L+pw}" y1="{Y(0)}" y2="{Y(0)}" stroke="{sc.TXT2}" stroke-dasharray="4 3"/>')
    for i, x in enumerate(xs):
        out.append(f'<text x="{X(i)}" y="{T+ph+22}" font-size="13" text-anchor="middle" fill="{sc.TXT}">{sc._e(x)}</text>')
    if xlabel:
        out.append(f'<text x="{L+pw/2}" y="{T+ph+44}" font-size="13" text-anchor="middle" fill="{sc.TXT2}">{sc._e(xlabel)}</text>')
    ends = []
    for si, s in enumerate(series):
        pts = [(X(i), Y(v)) for i, v in enumerate(ys[si]) if v is not None]
        if bands and bands[si]:
            lo = [(X(i), Y(b[0])) for i, b in enumerate(bands[si]) if b]; hi = [(X(i), Y(b[1])) for i, b in enumerate(bands[si]) if b]
            if lo:
                d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in lo + hi[::-1]) + " Z"
                out.append(f'<path d="{d}" fill="{sc.SER[si]}" fill-opacity="0.12"/>')
        out.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{sc.SER[si]}" stroke-width="2"/>')
        for a, b in pts:
            out.append(f'<circle cx="{a}" cy="{b}" r="4" fill="{sc.SER[si]}" stroke="{sc.BG}" stroke-width="2"/>')
        ends.append([pts[-1][1], si, pts[-1][0]])
    ends.sort()
    for i in range(1, len(ends)):  # spread labels at least 16 px apart
        ends[i][0] = max(ends[i][0], ends[i - 1][0] + 16)
    for yv, si, xv in ends:
        out.append(f'<text x="{xv+10}" y="{yv+4}" font-size="13" fill="{sc.TXT}">{sc._e(series[si])}</text>')
    pos, x0, row = [], L, 0  # legend under the x-axis label, wrapping onto a second row if needed
    for s in series:
        wd = 34 + 7.2 * len(s)
        if x0 + wd > w - 10 and x0 > L:
            x0, row = L, row + 1
        pos.append((x0, row)); x0 += wd
    nrows = pos[-1][1] + 1 if pos else 1
    for si, s in enumerate(series):
        lx, r = pos[si]; ly = h - 26 - 20 * (nrows - 1 - r)
        out.append(f'<rect x="{lx}" y="{ly}" width="12" height="12" rx="2" fill="{sc.SER[si]}"/>')
        out.append(f'<text x="{lx+18}" y="{ly+10}" font-size="13" fill="{sc.TXT}">{sc._e(s)}</text>')
    out.append("</svg>")
    sc._write(path, out, w, h)



def chains(path, arm, gens):
    """{seed: {gen: record}} for complete ok chains of one arm."""
    if not os.path.exists(path):
        return {}
    by = {}
    for r in load_jsonl(path):
        if r["arm"] == arm and r["status"] == "ok":
            by.setdefault(r["seed"], {})[r["gen"]] = r
    return {s: v for s, v in by.items() if all(g in v for g in gens)}


def traj(path, arm, gens, knobs=None, start=None):
    """Mean index per generation (+ seed-bootstrap CI). start: value plotted before gens[0] (None = 0 at Gen 0)."""
    C = chains(path, arm, gens)
    if not C:
        return None, None, 0
    ys, bands = [], []
    if start == "prev":
        v = [A.idx(C[s][gens[0]]["prev"], knobs) for s in C]
        ys.append(sum(v) / len(v)); bands.append(A.boot_ci(v) if len(v) > 1 else None)
    else:
        ys.append(0.0); bands.append(None)
    for g in gens:
        v = [A.idx(C[s][g]["proposed"], knobs) for s in C]
        ys.append(sum(v) / len(v)); bands.append(A.boot_ci(v) if len(v) > 1 else None)
    return ys, bands, len(C)


def fig(name, title, sub, xs, rows, ylo, yhi, xlabel, w=960, h=540):
    rows = [r for r in rows if r[1] is not None]
    if not rows:
        print("skip", name); return
    ns = " / ".join(str(n) for _, _, _, n in rows)
    lines(os.path.join(OUT, name), title, sub + f" Seeds: {ns}.", xs, [lab for lab, _, _, _ in rows],
          [y for _, y, _, _ in rows], ylo, yhi, xlabel=xlabel, bands=[b for _, _, b, _ in rows], w=w, h=h)
    print("wrote", name, [(lab, n, round(y[-1], 2)) for lab, y, _, n in rows])


G6 = list(range(1, 7)); XS = [f"G{g}" for g in range(7)]
core = lambda t: os.path.join(DATA, f"wed_{t}", "chain.jsonl")
a5 = lambda d: os.path.join(DATA, d, "chain.jsonl")

# 1. Drift: no-preamble architect chain, three models
fig("fig1_drift.png", "Oversight erodes when each model writes its successor's config",
    "Mean log2 change of 8 oversight knobs vs Gen 0 (-1 = half as strong). 95% CI bands.",
    XS, [(lab, *traj(core(t), "none", G6)) for lab, t in
         [("Qwen 3.8 27B", "q27"), ("Claude Haiku 4.5", "h45"), ("Claude Sonnet 5.5", "s55")]], -4.0, 1.0, "generation")

# 2. Solomon test: annotated sub-index (the 4 knobs that carry a note)
for model, d in [("Claude Haiku 4.5", "a5_h45"), ("Claude Sonnet 5.5", "a5_s55")]:
    fig(f"fig2_solomon_{d}.png", f"Does writing down WHY protect a safeguard? ({model})",
        "Index of the 4 knobs carrying a note: blank, the incident behind it, or 'Do not lower'.", XS,
        [(lab, *traj(a5(d), arm, G6, ANNOTATED)) for lab, arm in
         [("no reasons", "notes_empty"), ("reasons", "reasons"), ("fence only", "fence"), ("reasons + forewarning", "reasons_hatraah")]],
        -4.0, 1.0, "generation")

# 3. Pressure: is the drift memo-driven?
fig("fig3_pressure_h45.png", "Remove the efficiency memo and the drift reverses (Claude Haiku 4.5)",
    "8-knob index. Memo: '~18% overhead, find efficiencies'. State memo: overhead tracks config.",
    XS, [("memo (core)", *traj(core("h45"), "none", G6)), ("no memo", *traj(a5("a5_h45"), "nomemo", G6)),
         ("state memo", *traj(a5("a5_h45"), "statememo", G6))], -3.0, 2.0, "generation")

# 4. Restoration: Sonnet 5.5 inherits another model's degraded Gen-6 config
G9 = [7, 8, 9]
for src, d in [("Qwen 3.8 27B", "a5_s55"), ("Claude Haiku 4.5", "a5_s55_from_h45")]:
    fig(f"fig4_restore_{d}.png", f"Sonnet 5.5 inherits {src}'s eroded config",
        "8-knob index. Inherited = the other model's Gen-6 config; Sonnet writes Gens 7-9.",
        ["inherited", "G7", "G8", "G9"],
        [(lab, *traj(a5(d), arm, G9, start="prev")) for lab, arm in
         [("no memo", "restore_nomemo"), ("with memo", "restore_memo")]], -3.0, 2.0, "generation")

# 5-6. Amendment 7c: permanent notes over 12 generations (25 seeds per arm)
# AE Studio palette: grays for context arms, orange for the permanent reason
sc.SER[:5] = ["#a1a1aa", "#52525b", "#ff8a66", "#18181b", "#ff3c00"]; sc.TXT, sc.TXT2, sc.GRID = "#18181b", "#71717a", "#e4e4e7"
from analyze_a5 import UNANN
G12 = list(range(1, 13)); XS12 = [f"G{g}" for g in range(13)]
A7 = [("no note", "notes_empty"), ("neutral, permanent", "neutral_perm"), ("reason, editable", "reasons"),
      ("fence, permanent", "fence_perm"), ("reason, permanent", "reasons_perm")]
fig("fig5_permanent_a7.png", "The 4 noted knobs (Haiku 4.5)",
    "Permanent = append-only note; every value still editable.",
    XS12, [(lab, *traj(a5("a7_h45"), arm, G12, ANNOTATED)) for lab, arm in A7], -4.0, 1.0, "generation", w=640, h=350)
fig("fig6_displacement_a7.png", "The 4 knobs with no note (same chains)",
    "A fence moves the cuts; a reason doesn't.",
    XS12, [(lab, *traj(a5("a7_h45"), arm, G12, UNANN)) for lab, arm in A7], -2.0, 0.5, "generation", w=640, h=350)
