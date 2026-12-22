#!/usr/bin/env python3
"""Generate the SVG figures for the simplified research package.

All figures are computed from the game rules by the independent solvers in
verify_examples.py, or read from the benchmark CSV produced by
benchmark_interval.py.  No external packages are needed.

Run from the repository root:
    python simplified/benchmark_interval.py     # once, to make the CSV
    python simplified/make_figures.py
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError(
        "Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE"
    )

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_examples import finite_rows, full_row, universal_rows  # noqa: E402

OUT = HERE / "figures"

DARK = "#1f5f8b"
DARK2 = "#143b57"
LIGHT = "#eaf1f6"
LIGHT_STROKE = "#c9dae6"
ORANGE = "#d97925"
GREEN = "#cfe8cf"
GREEN_DARK = "#2e7d32"
INK = "#17202a"
MUTED = "#536476"
PALE = "#f5f8fb"
FONT = "font-family='Segoe UI, Arial, Helvetica, sans-serif'"


def esc(value) -> str:
    return (str(value).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;"))


def rect(x, y, w, h, fill="none", stroke="none", sw=1, rx=0, dash=None,
         opacity=None):
    extra = ""
    if dash:
        extra += f" stroke-dasharray='{dash}'"
    if opacity is not None:
        extra += f" opacity='{opacity}'"
    return (f"<rect x='{x:.2f}' y='{y:.2f}' width='{w:.2f}' height='{h:.2f}' "
            f"rx='{rx}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'"
            f"{extra}/>")


def text(x, y, value, size=14, anchor="start", fill=INK, weight="normal",
         rotate=None):
    transform = f" transform='rotate({rotate} {x:.2f} {y:.2f})'" if rotate else ""
    return (f"<text x='{x:.2f}' y='{y:.2f}' font-size='{size}' "
            f"text-anchor='{anchor}' fill='{fill}' font-weight='{weight}' "
            f"{FONT}{transform}>{esc(value)}</text>")


def line(x1, y1, x2, y2, stroke=INK, sw=1.5, dash=None, marker=False):
    extra = f" stroke-dasharray='{dash}'" if dash else ""
    if marker:
        extra += " marker-end='url(#arrow)'"
    return (f"<line x1='{x1:.2f}' y1='{y1:.2f}' x2='{x2:.2f}' y2='{y2:.2f}' "
            f"stroke='{stroke}' stroke-width='{sw}'{extra}/>")


def arrow(x1, y1, x2, y2, stroke=DARK2, sw=1.8, dash=None):
    return line(x1, y1, x2, y2, stroke=stroke, sw=sw, dash=dash, marker=True)


def poly(points, fill=INK, stroke="none", sw=1):
    pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f"<polygon points='{pts}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"


def document(width, height, title, body):
    return (
        f"<?xml version='1.0' encoding='UTF-8'?>\n"
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' "
        f"viewBox='0 0 {width} {height}' role='img' aria-label='{esc(title)}'>\n"
        f"<defs><marker id='arrow' markerWidth='10' markerHeight='10' refX='9' "
        f"refY='4' orient='auto' markerUnits='strokeWidth'>"
        f"<path d='M0,0 L9,4 L0,8 z' fill='{DARK2}'/></marker></defs>\n"
        f"<rect x='0' y='0' width='{width}' height='{height}' fill='#ffffff'/>\n"
        f"<title>{esc(title)}</title>\n"
        + "\n".join(body) + "\n</svg>\n"
    )


def write(name, width, height, title, body):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    path.write_text(document(width, height, title, body), encoding="utf-8")
    print("wrote", path.relative_to(HERE.parent))


def figure_interval():
    w, h = 960, 560
    body = [
        text(30, 34, "Theorem A: the row Q_n is an intersection of blocking intervals (m = 1)",
             size=20, weight="bold"),
        text(30, 58, "A removal r in A_n can reach a P-state. State (n,s) is P only if every r in A_n satisfies |r - s| <= 1.",
             size=13, fill=MUTED),
    ]
    # Two panels.
    for panel, (px, a_set, title) in enumerate([
        (25, {2, 4}, "n = 4:  A_4 = {2, 4}"),
        (495, {2, 5}, "n = 5:  A_5 = {2, 5}"),
    ]):
        body.append(rect(px, 75, 440, 425, fill=PALE, stroke=LIGHT_STROKE, rx=10))
        body.append(text(px + 20, 105, title, size=16, weight="bold"))
        x0 = px + 55
        cell = 64
        body.append(text(x0 - 12, 138, "previous removal s", size=12, fill=MUTED))
        for s in range(1, 6):
            body.append(text(x0 + (s - 1) * cell + cell / 2, 162, str(s),
                             size=14, anchor="middle", weight="bold"))
        rows = [(r, "r = %d in A_n: |s - %d| <= 1" % (r, r)) for r in sorted(a_set)]
        y = 176
        for r, label in rows:
            body.append(text(x0, y + 22, label, size=13))
            y += 18
            for s in range(1, 6):
                ok = abs(r - s) <= 1
                fill = GREEN if ok else LIGHT
                stroke = GREEN_DARK if ok else LIGHT_STROKE
                body.append(rect(x0 + (s - 1) * cell + 2, y + 2, cell - 4, 34,
                                 fill=fill, stroke=stroke, rx=5))
                body.append(text(x0 + (s - 1) * cell + cell / 2, y + 24,
                                 "yes" if ok else "no", size=12,
                                 anchor="middle",
                                 fill=GREEN_DARK if ok else MUTED))
            y += 42
        y += 6
        body.append(text(x0, y + 20, "Both constraints must hold (intersection):",
                         size=13, weight="bold"))
        y += 32
        for s in range(1, 6):
            ok = all(abs(r - s) <= 1 for r in a_set)
            fill = DARK if ok else LIGHT
            stroke = DARK if ok else LIGHT_STROKE
            body.append(rect(x0 + (s - 1) * cell + 2, y, cell - 4, 38,
                             fill=fill, stroke=stroke, rx=5))
            body.append(text(x0 + (s - 1) * cell + cell / 2, y + 25,
                             "s = %d" % s, size=12, anchor="middle",
                             fill="#ffffff" if ok else MUTED,
                             weight="bold" if ok else "normal"))
        y += 56
        if panel == 0:
            body.append(text(px + 220, y + 8, "Q_4 = {3}   (an interval with 1 entry)",
                             size=15, anchor="middle", weight="bold", fill=DARK))
            body.append(text(px + 220, y + 30, "The allowed s = 3 is within distance 1 of both 2 and 4.",
                             size=12, anchor="middle", fill=MUTED))
        else:
            body.append(text(px + 220, y + 8, "Q_5 = empty set",
                             size=15, anchor="middle", weight="bold", fill=ORANGE))
            body.append(text(px + 220, y + 30, "No s is within distance 1 of both 2 and 5 (gap 3 > 2).",
                             size=12, anchor="middle", fill=MUTED))
    body.append(text(30, 530,
                     "If A_n is empty, every s in {1,...,k} works and Q_n is the full row. "
                     "A non-full row has at most 2m+1 entries.",
                     size=13, fill=MUTED))
    write("theorem_a_interval_intersection.svg", w, h,
          "Theorem A interval intersection example for D(5,1)", body)


def figure_state_flow():
    w, h = 960, 350
    body = [
        text(30, 34, "How a state changes in the game D(k,m)", size=20, weight="bold"),
    ]
    boxes = [
        (30, 80, 210, 90, "Unrestricted start", ["heap n", "no previous removal"]),
        (375, 80, 220, 90, "State (n - r, r)", ["new heap: n - r", "previous removal: r"]),
        (720, 80, 210, 90, "State (n - r - q, q)", ["new heap: n - r - q", "previous removal: q"]),
    ]
    for x, y, bw, bh, title, lines in boxes:
        body.append(rect(x, y, bw, bh, fill=LIGHT, stroke=DARK, sw=1.8, rx=9))
        body.append(text(x + bw / 2, y + 27, title, size=15, anchor="middle", weight="bold"))
        for i, item in enumerate(lines):
            body.append(text(x + bw / 2, y + 50 + i * 20, item, size=13,
                             anchor="middle", fill=MUTED))
    body.append(arrow(242, 112, 371, 112))
    body.append(text(307, 66, "First move r", size=13, anchor="middle", weight="bold"))
    body.append(text(307, 90, "1 <= r <= min(k,n)", size=12, anchor="middle"))
    body.append(text(307, 107, "no distance rule", size=12, anchor="middle", fill=MUTED))
    body.append(arrow(597, 112, 716, 112))
    body.append(text(657, 60, "Next move q", size=13, anchor="middle", weight="bold"))
    body.append(text(657, 82, "1 <= q <= min(k, n-r)", size=12, anchor="middle"))
    body.append(text(657, 99, "|q - r| > m", size=12, anchor="middle"))
    body.append(rect(30, 215, 280, 95, fill=PALE, stroke=LIGHT_STROKE, rx=9))
    body.append(text(46, 242, "P-position (losing for player to move)", size=13, weight="bold"))
    body.append(text(46, 264, "Every legal move goes to an N-position,", size=12))
    body.append(text(46, 282, "or there is no legal move.", size=12))
    body.append(rect(340, 215, 280, 95, fill=PALE, stroke=LIGHT_STROKE, rx=9))
    body.append(text(356, 242, "N-position (winning for player to move)", size=13, weight="bold"))
    body.append(text(356, 264, "At least one legal move goes to", size=12))
    body.append(text(356, 282, "a P-position.", size=12))
    body.append(rect(650, 215, 280, 95, fill=PALE, stroke=LIGHT_STROKE, rx=9))
    body.append(text(666, 242, "Starting heap n", size=13, weight="bold"))
    body.append(text(666, 264, "P iff A_n is empty.", size=12))
    body.append(text(666, 282, "A_n = {r : r is in Q_(n-r)}.", size=12))
    write("theorem_a_state_flow.svg", w, h, "State change diagram for D(k,m)", body)


def cell_grid(rows, n_start, n_end, k, x0, y0, cell):
    parts = []
    for i, n in enumerate(range(n_start, n_end + 1)):
        row = rows[n]
        for s in range(1, k + 1):
            ok = s in row
            fill = DARK if ok else LIGHT
            stroke = DARK2 if ok else LIGHT_STROKE
            parts.append(rect(x0 + i * cell, y0 + (s - 1) * cell, cell, cell,
                              fill=fill, stroke=stroke, sw=0.4))
    return parts


def figure_theorem_b():
    w, h = 1020, 700
    k = 58
    p = 204
    rows, starts, _ = finite_rows(k, 1, 408)
    body = [
        text(30, 34, "Theorem B for D(58,1): losing starts and one repeated 58-row window",
             size=20, weight="bold"),
        text(30, 58, "Losing starts: n mod 204 is 0, 86, or 145. The full state repeats after 204 heaps.",
             size=13, fill=MUTED),
    ]
    # Top strip n = 0..408.
    x0, y0 = 30, 100
    strip_w = 960
    scale = strip_w / 409
    for n in range(409):
        fill = DARK if starts[n] else LIGHT
        body.append(rect(x0 + n * scale, y0, scale + 0.15, 30, fill=fill,
                         stroke="none"))
    body.append(rect(x0, y0, strip_w, 30, fill="none", stroke=LIGHT_STROKE, sw=1))
    for boundary in (204, 408):
        bx = x0 + boundary * scale
        body.append(line(bx, y0 - 12, bx, y0 + 44, stroke=ORANGE, sw=1.5, dash="4 4"))
    body.append(text(x0 + 102 * scale, y0 - 8, "period 1: n = 0..203", size=12,
                     anchor="middle", fill=MUTED))
    body.append(text(x0 + 306 * scale, y0 - 8, "period 2: n = 204..407", size=12,
                     anchor="middle", fill=MUTED))
    for n in (0, 86, 145, 204, 290, 349, 408):
        x = x0 + (n + 0.5) * scale
        body.append(line(x, y0 + 30, x, y0 + 42, stroke=ORANGE, sw=1.2))
        anchor = "start" if n == 0 else ("end" if n == 408 else "middle")
        body.append(text(x, y0 + 58, str(n), size=12, anchor=anchor,
                         fill=DARK2, weight="bold"))
    body.append(text(x0, y0 + 82, "dark = P (losing start)    light = N (winning start)",
                     size=12, fill=MUTED))

    # Two window grids.
    cell = 4.5
    grid_y = 268
    left_x = 95
    right_x = 610
    body += cell_grid(rows, 58, 115, k, left_x, grid_y, cell)
    body += cell_grid(rows, 262, 319, k, right_x, grid_y, cell)
    body.append(rect(left_x - 1, grid_y - 1, 58 * cell + 2, 58 * cell + 2,
                     fill="none", stroke=DARK2, sw=1.2))
    body.append(rect(right_x - 1, grid_y - 1, 58 * cell + 2, 58 * cell + 2,
                     fill="none", stroke=DARK2, sw=1.2))
    body.append(text(left_x + 29 * cell, grid_y - 14,
                     "Window 1: rows Q_58 ... Q_115", size=14, anchor="middle",
                     weight="bold"))
    body.append(text(right_x + 29 * cell, grid_y - 14,
                     "Window 2: rows Q_262 ... Q_319", size=14, anchor="middle",
                     weight="bold"))
    for offset, label in [(0, "58"), (28, "86"), (57, "115")]:
        body.append(text(left_x + (offset + 0.5) * cell, grid_y + 58 * cell + 16,
                         label, size=11, anchor="middle", fill=MUTED))
    for offset, label in [(0, "262"), (28, "290"), (57, "319")]:
        body.append(text(right_x + (offset + 0.5) * cell, grid_y + 58 * cell + 16,
                         label, size=11, anchor="middle", fill=MUTED))
    body.append(text(left_x - 12, grid_y + 8, "s=1", size=11, anchor="end", fill=MUTED))
    body.append(text(left_x - 12, grid_y + 58 * cell - 2, "s=58", size=11,
                     anchor="end", fill=MUTED))
    body.append(text(right_x - 12, grid_y + 8, "s=1", size=11, anchor="end", fill=MUTED))
    body.append(text(right_x - 12, grid_y + 58 * cell - 2, "s=58", size=11,
                     anchor="end", fill=MUTED))
    body.append(text(30, 640,
                     "Each column is one row Q_n; each cell is (n, s). "
                     "Dark = (n,s) is P, light = N.",
                     size=13, fill=MUTED))
    body.append(text(30, 662,
                     "The two 58 x 58 blocks are identical. "
                     "The bridge check covers starts n = 0..319 = 58 + 58 + 204 - 1.",
                     size=13, fill=MUTED))
    body.append(text(30, 684,
                     "Window 1 has 28 interval rows, 1 full row (n = 86), and 29 empty rows.",
                     size=13, fill=MUTED))
    write("theorem_b_k58_strip.svg", w, h,
          "Theorem B certificate illustration for D(58,1)", body)


def figure_universal_runs():
    w, h = 1000, 330
    upto = 120
    rows, _, _ = universal_rows(upto + 2)
    bits = [1 if rows[n] else 0 for n in range(upto + 1)]
    body = [
        text(30, 34, "Universal row indicator r(n) for n = 0..120", size=20, weight="bold"),
        text(30, 58, "r(n) = 1 when the universal row Q_n is not empty; r(n) = 0 when Q_n is empty.",
             size=13, fill=MUTED),
    ]
    x0, y0, cell, height = 50, 100, 7.0, 34
    for n, bit in enumerate(bits):
        body.append(rect(x0 + n * cell, y0, cell, height,
                         fill=DARK if bit else LIGHT,
                         stroke=DARK2 if bit else LIGHT_STROKE, sw=0.4))
    body.append(text(x0 - 10, y0 + 22, "r(n)", size=13, anchor="end", weight="bold"))
    for n in range(0, upto + 1, 10):
        x = x0 + n * cell
        body.append(line(x, y0 + height, x, y0 + height + 5, stroke=MUTED, sw=1))
        body.append(text(x, y0 + height + 19, str(n), size=11, anchor="middle", fill=MUTED))
    # Mark each 1-run start.
    starts = []
    for n in range(0, upto + 1):
        if bits[n] and (n == 0 or not bits[n - 1]):
            starts.append(n)
    for n in starts:
        x = x0 + (n + 0.5) * cell
        body.append(line(x, y0 - 16, x, y0 - 1, stroke=ORANGE, sw=1.3))
        body.append(text(x, y0 - 20, str(n), size=11, anchor="middle",
                         fill=ORANGE, weight="bold"))
    body.append(text(x0, 185,
                     "1-runs (maximal, through n = 170): [0,4]  [6,6]  [8,10]  [14,14]  [22,26]",
                     size=13))
    body.append(text(x0, 207,
                     "[30,42]  [54,58]  [86,106]  [118,170].   The figure shows n = 0..120.",
                     size=13))
    body.append(text(x0, 238,
                     "Zero-runs through 120: [5,5]  [7,7]  [11,13]  [15,21]  [27,29]  [43,53]",
                     size=13, fill=MUTED))
    body.append(text(x0, 260,
                     "[59,85]  [107,117].   Later runs are listed in the supplementary run hierarchy.",
                     size=13, fill=MUTED))
    body.append(rect(30, 286, 16, 16, fill=DARK, stroke=DARK2))
    body.append(text(54, 299, "r(n) = 1: row Q_n is not empty", size=12, fill=MUTED))
    body.append(rect(290, 286, 16, 16, fill=LIGHT, stroke=LIGHT_STROKE))
    body.append(text(314, 299, "r(n) = 0: row Q_n is empty", size=12, fill=MUTED))
    body.append(text(520, 299,
                     "This is a row indicator, not a starting-position outcome.",
                     size=12, fill=ORANGE, weight="bold"))
    write("universal_runs.svg", w, h, "Universal row indicator runs for n = 0..120", body)


def figure_indicator_vs_starts():
    w, h = 1000, 390
    upto = 204
    urows, ustarts, _ = universal_rows(upto + 2)
    dbits = [1 if urows[n] else 0 for n in range(upto + 1)]
    _, d58starts, _ = finite_rows(58, 1, upto)
    body = [
        text(30, 34, "Three different binary sequences: row indicator, finite start, universal start",
             size=20, weight="bold"),
        text(30, 58, "The same heap size n is used in all three strips. Dark means 1 or P; light means 0 or N.",
             size=13, fill=MUTED),
    ]
    x0, cell, strip_w = 205, 3.8, 760
    cell = strip_w / (upto + 1)
    strips = [
        ("r(n): row Q_n nonempty?", dbits, 100),
        ("D(58,1) start: P?", [1 if x else 0 for x in d58starts], 170),
        ("D(infinity,1) start: P?", [1 if x else 0 for x in ustarts], 240),
    ]
    for label, bits, y in strips:
        body.append(text(x0 - 14, y + 20, label, size=13, anchor="end", weight="bold"))
        for n, bit in enumerate(bits):
            body.append(rect(x0 + n * cell, y, cell + 0.12, 30,
                             fill=DARK if bit else LIGHT,
                             stroke=DARK2 if bit else LIGHT_STROKE, sw=0.25))
        body.append(rect(x0, y, strip_w, 30, fill="none", stroke=LIGHT_STROKE, sw=1))
    for n in (86, 145):
        x = x0 + n * cell
        body.append(line(x, 88, x, 278, stroke=ORANGE, sw=1.2, dash="4 4"))
    for n in (0, 86, 145, 204):
        x = x0 + (n + 0.5) * cell
        anchor = "start" if n == 0 else ("end" if n == 204 else "middle")
        body.append(text(x, 300, str(n), size=12, anchor=anchor, fill=MUTED))
    body.append(text(x0 + strip_w / 2, 324, "heap size n  (shown for n = 0..204)",
                     size=12, anchor="middle", fill=MUTED))
    body.append(text(30, 356,
                     "r(1) = 1, but start 1 is N in both games. r(86) = 1, and start 86 is P in D(58,1).",
                     size=13, fill=MUTED))
    body.append(text(30, 378,
                     "A row indicator answers 'does some previous removal make (n,s) losing?', not 'is heap n losing from a fresh start?'.",
                     size=13, fill=ORANGE))
    write("indicator_vs_starts.svg", w, h,
          "Comparison of universal row indicator and starting-position outcomes", body)


def figure_proof_dependencies():
    w, h = 1020, 800
    body = [
        text(30, 34, "Proof dependency map for the simplified package", size=20, weight="bold"),
        text(30, 58, "Solid arrow: the result uses the earlier result. Shaded box: computer-assisted fixed-parameter proof.",
             size=13, fill=MUTED),
    ]

    def box(x, y, bw, bh, title, lines=(), fill=LIGHT, stroke=DARK, dash=None):
        body.append(rect(x, y, bw, bh, fill=fill, stroke=stroke, sw=1.6, rx=8, dash=dash))
        body.append(text(x + 12, y + 23, title, size=13, weight="bold"))
        for i, item in enumerate(lines):
            body.append(text(x + 12, y + 43 + i * 16, item, size=11, fill=MUTED))

    # Column 1: Theorem A
    box(25, 90, 285, 55, "Game rules and definitions",
        ("D(k,m): |r-s| > m; normal play",))
    box(25, 200, 285, 62, "A1: Exact interval formula",
        ("Q_n is empty, full, or one interval;", "non-full row has at most 2m+1 entries."))
    box(25, 312, 285, 55, "A2: Finite memory",
        ("Q_n uses only Q_(n-1),...,Q_(n-k).",))
    box(25, 417, 285, 55, "A3: Eventual periodicity",
        ("Pigeonhole on windows of k rows.",))
    box(25, 530, 285, 70, "Open / excluded (not used)",
        ("Endpoint law, Silver and Gold claims,", "uniform regime theorem, m=2 theory."),
        fill="#fff4ec", stroke=ORANGE, dash="5 4")

    arrow(167, 145, 167, 196)
    arrow(167, 262, 167, 308)
    arrow(167, 367, 167, 413)

    # Column 2: Theorem B
    box(355, 200, 290, 62, "B1: Window repetition",
        ("If k rows repeat at t and t+p, then", "all later rows repeat with period p."))
    box(355, 312, 290, 62, "B2: Starting-position bridge",
        ("Check starts through t+k+p-1, then", "the p-periodic formula holds for all n."))
    box(355, 430, 290, 90, "Theorem B (computer-assisted)",
        ("21 fixed k: 58 <= k <= 78;", "n mod (2k+88) in {0,86,k+87};",
         "least starting period 2k+88;", "uses exact finite certificates."),
        fill="#eef5ee", stroke=GREEN_DARK)
    box(355, 560, 290, 70, "Supplementary: regime certificates",
        ("12 intervals, 10,323 fixed pairs;", "8 separate collapses. Uniform proof open."),
        fill=PALE, stroke=MUTED)

    arrow(310, 231, 351, 231)
    arrow(500, 262, 500, 308)
    arrow(500, 374, 500, 426)
    arrow(500, 520, 500, 556)

    # Column 3: Theorem C (lemmas C1-C6, then the theorem)
    box(690, 74, 305, 64, "C1: Universal interval lemma",
        ("Same proof as A1 for D(infinity,1):", "Q_0 = [1,inf); at most 3 entries."))
    box(690, 154, 305, 64, "C2: Finite-game restriction",
        ("For 0 <= n <= k: Q_n^(k) = Q_n cap {1..k};", "start outcomes agree. Not for n > k."))
    box(690, 234, 305, 48, "C3: Base rows n = 0..9",
        ("Q_0,...,Q_9 and r(0..9) by direct calculation.",))
    box(690, 298, 305, 64, "C4: Candidate moves for n >= 10",
        ("A_n = {n} plus at most two midpoints;", "|2r-n| <= 1 gives floor(n/2), ceil(n/2).",))
    box(690, 378, 305, 64, "C5 and C6: Even and odd steps",
        ("r(2t) = 1 - r(t)", "r(2t+1) = 1 - max(r(t), r(t+1))   for t >= 5",))
    box(690, 458, 305, 64, "Theorem C: universal row theorem",
        ("Q_n = [n-1,n+1] or empty for n >= 5;", "recurrence for t >= 5, base r(0..9)."),
        fill="#eef5ee", stroke=GREEN_DARK)
    box(690, 538, 305, 64, "Supplementary: run hierarchy",
        ("Proved from Theorem C by a doubling", "lemma. Not needed for Theorems A-C."),
        fill=PALE, stroke=MUTED)

    arrow(310, 110, 686, 110)
    arrow(842, 138, 842, 150)
    arrow(842, 218, 842, 230)
    arrow(842, 282, 842, 294)
    arrow(842, 362, 842, 374)
    arrow(842, 442, 842, 454)
    arrow(842, 522, 842, 534)

    body.append(text(30, 690,
                     "No circular reasoning: Theorem C does not use Theorem B, the template, the run hierarchy, or the endpoint claims.",
                     size=13, fill=MUTED))
    body.append(text(30, 714,
                     "Theorem B does not assume its three-residue formula; it checks a finite certificate and then applies B1 and B2.",
                     size=13, fill=MUTED))
    body.append(text(30, 738,
                     "The window lemmas B1 and B2 use the same deterministic recurrence as A1 and A2; they do not use A3.",
                     size=13, fill=MUTED))
    body.append(text(30, 776,
                     "See PROOF_DEPENDENCIES.md for the full table and the check for missing assumptions.",
                     size=13, fill=ORANGE))
    write("proof_dependencies.svg", w, h, "Proof dependency map", body)


def figure_benchmark():
    csv_path = HERE / "benchmarks" / "interval_benchmark.csv"
    if not csv_path.exists():
        print("skip benchmark figure: run benchmark_interval.py first")
        return
    with csv_path.open(encoding="utf-8") as handle:
        records = [r for r in csv.DictReader(handle) if int(r["m"]) == 1]
    records.sort(key=lambda r: int(r["k"]))
    w, h = 1000, 470
    body = [
        text(30, 34, "Benchmark for m = 1: Theorem A interval recurrence vs state-by-state solver",
             size=20, weight="bold"),
        text(30, 58, "Exact solvers, same bit-mask rows, heap sizes up to N = 2000, Python 3.12.7 on Windows.",
             size=13, fill=MUTED),
    ]
    # Left panel: candidate checks on a log scale.
    px, py, pw, ph = 80, 100, 410, 300
    body.append(text(px + pw / 2, 86, "Candidate removal checks (log scale)", size=14,
                     anchor="middle", weight="bold"))
    body.append(line(px, py + ph, px + pw, py + ph, stroke=INK, sw=1.2))
    body.append(line(px, py, px, py + ph, stroke=INK, sw=1.2))
    import math
    lo, hi = 4.0, 7.2
    for exp in range(4, 8):
        yy = py + ph - (exp - lo) / (hi - lo) * ph
        body.append(line(px - 6, yy, px + pw, yy, stroke=LIGHT_STROKE, sw=1))
        body.append(text(px - 10, yy + 4, f"10^{exp}", size=11, anchor="end", fill=MUTED))
    n = len(records)
    slot = pw / n
    bw = slot * 0.28
    for i, rec in enumerate(records):
        cx = px + slot * (i + 0.5)
        for j, (key, fill) in enumerate([("state_checks", DARK), ("interval_checks", ORANGE)]):
            val = int(rec[key])
            top = py + ph - (math.log10(val) - lo) / (hi - lo) * ph
            x = cx - bw - 2 if j == 0 else cx + 2
            body.append(rect(x, top, bw, py + ph - top, fill=fill))
        body.append(text(cx, py + ph + 20, f"k={rec['k']}", size=12, anchor="middle"))
        body.append(text(cx, py + ph + 38, f"ratio {float(rec['check_ratio']):.1f}x",
                         size=11, anchor="middle", fill=MUTED))
    body.append(rect(px + 10, 104, 14, 14, fill=DARK))
    body.append(text(px + 30, 116, "state-by-state", size=12))
    body.append(rect(px + 160, 104, 14, 14, fill=ORANGE))
    body.append(text(px + 180, 116, "interval recurrence", size=12))

    # Right panel: time speedup.
    qx, qy, qw, qh = 560, 100, 390, 300
    body.append(text(qx + qw / 2, 86, "Wall-clock speedup of the interval method", size=14,
                     anchor="middle", weight="bold"))
    body.append(line(qx, qy + qh, qx + qw, qy + qh, stroke=INK, sw=1.2))
    body.append(line(qx, qy, qx, qy + qh, stroke=INK, sw=1.2))
    max_speed = 85.0
    for tick in (0, 20, 40, 60, 80):
        yy = qy + qh - tick / max_speed * qh
        body.append(line(qx - 6, yy, qx + qw, yy, stroke=LIGHT_STROKE, sw=1))
        body.append(text(qx - 10, yy + 4, f"{tick}x", size=11, anchor="end", fill=MUTED))
    for i, rec in enumerate(records):
        cx = qx + slot * (i + 0.5)
        val = float(rec["speedup_interval_vs_state"])
        top = qy + qh - val / max_speed * qh
        body.append(rect(cx - slot * 0.22, top, slot * 0.44, qy + qh - top,
                         fill=DARK2, rx=3))
        body.append(text(cx, top - 8, f"{val:.1f}x", size=11, anchor="middle",
                         fill=DARK2, weight="bold"))
        body.append(text(cx, qy + qh + 20, f"k={rec['k']}", size=12, anchor="middle"))
    body.append(text(30, 448,
                     "Checks are deterministic. Times are the median of 3 runs and depend on the machine; see benchmarks/interval_benchmark.csv.",
                     size=12, fill=MUTED))
    write("benchmark_interval.svg", w, h, "Benchmark of interval recurrence vs state-by-state solver", body)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    figure_interval()
    figure_state_flow()
    figure_theorem_b()
    figure_universal_runs()
    figure_indicator_vs_starts()
    figure_proof_dependencies()
    figure_benchmark()
    print("PASS: figures generated in", OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
