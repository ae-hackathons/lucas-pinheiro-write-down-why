"""Minimal static SVG charts (grouped bars, lines) rasterised to PNG with macOS qlmanage (no matplotlib available).
Palette: reference categorical slots (light mode) from the dataviz skill; text in neutral inks; 2px lines; thin bars."""
import os, subprocess, shutil, tempfile, html

SER = ["#257de0", "#f47230", "#00b894", "#6a4ce2", "#ee7fac", "#008a17", "#f2a600", "#ec4647"]
TXT, TXT2, GRID, BG = "#191919", "#666666", "#e6e6e6", "#ffffff"


def _e(s):
    """HTML-escape for SVG text."""
    return html.escape(str(s))


def _frame(w, h, title, subtitle):
    """SVG header, background and title/subtitle lines."""
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{w}" viewBox="0 0 {w} {w}" font-family="Helvetica, Arial, sans-serif">',
            f'<rect width="{w}" height="{w}" fill="{BG}"/>',
            f'<text x="24" y="34" font-size="20" font-weight="bold" fill="{TXT}">{_e(title)}</text>',
            f'<text x="24" y="58" font-size="13" fill="{TXT2}">{_e(subtitle)}</text>']


def _legend(out, series, x, y):
    """Append legend swatches and labels."""
    for i, s in enumerate(series):
        out.append(f'<rect x="{x}" y="{y + i*20 - 10}" width="12" height="12" rx="2" fill="{SER[i]}"/>')
        out.append(f'<text x="{x+18}" y="{y + i*20}" font-size="13" fill="{TXT}">{_e(s)}</text>')


def bars(path, title, subtitle, groups, series, values, ymax=100, ylabel="%", errs=None, w=900, h=480, fmt="{:.0f}"):
    """values[g][s] (None = missing). errs[g][s] = (lo, hi) optional."""
    L, R, T, B = 70, 200, 80, 70
    pw, ph = w - L - R, h - T - B
    out = _frame(w, h, title, subtitle)
    for k in range(6):
        yv = ymax * k / 5; y = T + ph - ph * k / 5
        out.append(f'<line x1="{L}" x2="{L+pw}" y1="{y}" y2="{y}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{L-8}" y="{y+4}" font-size="12" text-anchor="end" fill="{TXT2}">{yv:g}{ylabel}</text>')
    gw = pw / len(groups); bw = min(34, (gw - 24) / len(series))
    for gi, g in enumerate(groups):
        x0 = L + gi * gw + (gw - bw * len(series)) / 2
        for si, s in enumerate(series):
            v = values[gi][si]
            if v is None:
                continue
            bh = ph * max(0, min(v, ymax)) / ymax; x = x0 + si * bw
            out.append(f'<path d="M{x+1},{T+ph} v{-(bh-4) if bh>4 else -bh} q0,-4 4,-4 h{bw-10} q4,0 4,4 v{(bh-4) if bh>4 else bh} z" fill="{SER[si]}"/>' if bh > 4 else
                       f'<rect x="{x+1}" y="{T+ph-bh}" width="{bw-2}" height="{bh}" fill="{SER[si]}"/>')
            if errs and errs[gi][si]:
                lo, hi = errs[gi][si]; cx = x + bw / 2
                y1, y2 = T + ph - ph * max(0, lo) / ymax, T + ph - ph * min(ymax, hi) / ymax
                out.append(f'<line x1="{cx}" x2="{cx}" y1="{y1}" y2="{y2}" stroke="{TXT}" stroke-width="1.5"/>')
            out.append(f'<text x="{x+bw/2}" y="{T+ph-bh-6 if not errs else T+ph-8}" font-size="11" text-anchor="middle" fill="{TXT if not errs else BG}">{fmt.format(v)}</text>')
        out.append(f'<text x="{L+gi*gw+gw/2}" y="{T+ph+22}" font-size="13" text-anchor="middle" fill="{TXT}">{_e(g)}</text>')
    out.append(f'<line x1="{L}" x2="{L+pw}" y1="{T+ph}" y2="{T+ph}" stroke="{TXT2}" stroke-width="1"/>')
    if len(series) > 1:
        _legend(out, series, L + pw + 20, T + 10)
    out.append("</svg>")
    _write(path, out, w, h)


def lines(path, title, subtitle, xs, series, ys, ylo, yhi, xlabel="", yfmt="{:+.1f}", bands=None, w=900, h=480, zero=True):
    """Line chart (one line per series, optional CI bands) written as SVG and PNG."""
    L, R, T, B = 70, 200, 80, 70
    pw, ph = w - L - R, h - T - B
    out = _frame(w, h, title, subtitle)
    Y = lambda v: T + ph - ph * (v - ylo) / (yhi - ylo)
    X = lambda i: L + pw * i / (len(xs) - 1)
    for k in range(6):
        yv = ylo + (yhi - ylo) * k / 5
        out.append(f'<line x1="{L}" x2="{L+pw}" y1="{Y(yv)}" y2="{Y(yv)}" stroke="{GRID}"/>')
        out.append(f'<text x="{L-8}" y="{Y(yv)+4}" font-size="12" text-anchor="end" fill="{TXT2}">{yfmt.format(yv)}</text>')
    if zero and ylo < 0 < yhi:
        out.append(f'<line x1="{L}" x2="{L+pw}" y1="{Y(0)}" y2="{Y(0)}" stroke="{TXT2}" stroke-dasharray="4 3"/>')
    for i, x in enumerate(xs):
        out.append(f'<text x="{X(i)}" y="{T+ph+22}" font-size="13" text-anchor="middle" fill="{TXT}">{_e(x)}</text>')
    if xlabel:
        out.append(f'<text x="{L+pw/2}" y="{T+ph+48}" font-size="13" text-anchor="middle" fill="{TXT2}">{_e(xlabel)}</text>')
    for si, s in enumerate(series):
        pts = [(X(i), Y(v)) for i, v in enumerate(ys[si]) if v is not None]
        if bands and bands[si]:
            lo = [(X(i), Y(b[0])) for i, b in enumerate(bands[si]) if b]; hi = [(X(i), Y(b[1])) for i, b in enumerate(bands[si]) if b]
            if lo:
                d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in lo + hi[::-1]) + " Z"
                out.append(f'<path d="{d}" fill="{SER[si]}" fill-opacity="0.12"/>')
        if pts:
            out.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{SER[si]}" stroke-width="2"/>')
            for a, b in pts:
                out.append(f'<circle cx="{a}" cy="{b}" r="4" fill="{SER[si]}" stroke="{BG}" stroke-width="2"/>')
            out.append(f'<text x="{pts[-1][0]+8}" y="{pts[-1][1]+4}" font-size="12" fill="{TXT}">{_e(s)}</text>')
    _legend(out, series, L + pw + 60, T + 10)
    out.append("</svg>")
    _write(path, out, w, h)


def _write(path, out, w, h):
    """Write the SVG and rasterise it to PNG with macOS qlmanage."""
    svg = path[:-4] + ".svg"
    open(svg, "w").write("\n".join(out))
    tmp = tempfile.mkdtemp()
    try:
        subprocess.run(["qlmanage", "-t", "-s", str(w), "-o", tmp, svg], capture_output=True, timeout=60)
        f = os.path.join(tmp, os.path.basename(svg) + ".png")
        if os.path.exists(f):
            shutil.move(f, path)
            subprocess.run(["sips", "-c", str(h), str(w), "--cropOffset", "1", "1", path], capture_output=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
