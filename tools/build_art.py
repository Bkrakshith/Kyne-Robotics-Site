#!/usr/bin/env python3
"""Write the line art in assets/img/community/ as SVG.

Every drawing shares one style: thin periwinkle lines and dots on the night background,
over a faint dot grid. Court sizes are to scale (badminton 13.40 x 6.10 m, padel 20 x 10 m).

    python3 tools/build_art.py
"""
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img" / "community"

NIGHT = "#07080d"
LINE = "#9aa0ff"
SOFT = "#c9d0f2"
ACCENT = "#6c6cf4"


def svg(w, h, body, style=""):
    style_block = f"<style>{style}</style>" if style else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'preserveAspectRatio="xMidYMid slice">'
        f"<defs>"
        f'<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">'
        f'<circle cx="14" cy="14" r="1.2" fill="#ffffff" fill-opacity=".07"/></pattern>'
        f'<radialGradient id="glow"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".9"/>'
        f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="wash" cx=".7" cy=".35" r=".75"><stop offset="0" stop-color="#232659" stop-opacity=".85"/>'
        f'<stop offset="1" stop-color="{NIGHT}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".42"/>'
        f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient>'
        f"</defs>{style_block}"
        f'<rect width="{w}" height="{h}" fill="{NIGHT}"/>'
        f'<rect width="{w}" height="{h}" fill="url(#wash)"/>'
        f'<rect width="{w}" height="{h}" fill="url(#grid)"/>'
        f"{body}</svg>\n"
    )


def line(x1, y1, x2, y2, width=2.2, color=LINE, opacity=.6, extra=""):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
            f'stroke-opacity="{opacity}" stroke-width="{width}" stroke-linecap="round"{extra}/>')


def rect(x, y, w, h, width=2.2, opacity=.6):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="{LINE}" '
            f'stroke-opacity="{opacity}" stroke-width="{width}"/>')


def dot(x, y, r=6, fill=ACCENT, opacity=1, glow=0):
    halo = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{glow}" fill="url(#glow)" opacity=".55"/>' if glow else ""
    return halo + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" fill-opacity="{opacity}"/>'


def ring(x, y, r=11, width=2.2, color=SOFT, opacity=.8):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{color}" '
            f'stroke-opacity="{opacity}" stroke-width="{width}"/>')


def dotted(d, width=5, gap=17, color=SOFT, opacity=.85, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<path{c} d="{d}" fill="none" stroke="{color}" stroke-opacity="{opacity}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-dasharray="0 {gap}"/>')


# ---------- Courts ----------

def badminton(s):
    """Badminton doubles court, 13.40 m long and 6.10 m wide, drawn lengthwise at s px per metre."""
    L, W = 13.40, 6.10
    net = L / 2
    parts = [rect(0, 0, L * s, W * s, width=2.6, opacity=.7)]
    for y in (0.46, W - 0.46):                       # singles sidelines
        parts.append(line(0, y * s, L * s, y * s))
    for x in (net - 1.98, net + 1.98, 0.76, L - 0.76):   # short service lines, doubles long service lines
        parts.append(line(x * s, 0, x * s, W * s))
    parts.append(line(0, W / 2 * s, (net - 1.98) * s, W / 2 * s))   # centre lines
    parts.append(line((net + 1.98) * s, W / 2 * s, L * s, W / 2 * s))
    parts.append(line(net * s, -0.35 * s, net * s, (W + 0.35) * s, width=3.4, color=SOFT, opacity=.85))  # net
    parts.append(dot(net * s, -0.35 * s, 5, SOFT, .9))
    parts.append(dot(net * s, (W + 0.35) * s, 5, SOFT, .9))
    return "".join(parts)


def padel(s):
    """Padel court, 20 m by 10 m: service lines 6.95 m from the net, glass walls at each end."""
    L, W = 20.0, 10.0
    net = L / 2
    parts = [rect(0, 0, L * s, W * s, width=2.6, opacity=.7)]
    for x in (net - 6.95, net + 6.95):
        parts.append(line(x * s, 0, x * s, W * s))
    parts.append(line((net - 6.95) * s, W / 2 * s, (net + 6.95) * s, W / 2 * s))
    parts.append(line(net * s, -0.3 * s, net * s, (W + 0.3) * s, width=3.4, color=SOFT, opacity=.85))
    # Back walls and the first 4 m of the side walls are glass: drawn as a heavier outer line
    g = 0.45 * s
    for x0 in (0, L):
        sign = -1 if x0 == 0 else 1
        xs = x0 * s + sign * g
        parts.append(line(xs, -g, xs, W * s + g, width=5, color=SOFT, opacity=.5))
        x_in = (x0 - sign * 4) * s
        parts.append(line(xs, -g, x_in, -g, width=5, color=SOFT, opacity=.5))
        parts.append(line(xs, W * s + g, x_in, W * s + g, width=5, color=SOFT, opacity=.5))
    return "".join(parts)


def players(points, accent_index=None):
    out = []
    for i, (x, y) in enumerate(points):
        if i == accent_index:
            out.append(dot(x, y, 9, ACCENT, 1, glow=40))
        else:
            out.append(ring(x, y))
    return "".join(out)


# ---------- Running route ----------

def catmull(points, closed=False):
    pts = points + points[:3] if closed else [points[0]] + points + [points[-1]]
    d = f"M{pts[1][0]:.1f},{pts[1][1]:.1f}"
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def route(points, closed=True, cls=""):
    d = catmull(points, closed)
    return (f'<path d="{d}" fill="none" stroke="{LINE}" stroke-opacity=".28" stroke-width="16" stroke-linejoin="round"/>'
            + dotted(d, width=5.5, gap=19, cls=cls)
            + ring(points[0][0], points[0][1], r=16, width=3)
            + dot(points[0][0], points[0][1], 6, ACCENT, 1, glow=46))


def river(points, width=60):
    d = catmull(points)
    return (f'<path d="{d}" fill="none" stroke="#1c1f45" stroke-width="{width}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{LINE}" stroke-opacity=".12" stroke-width="2"/>')


# ---------- Cinema ----------

def cinema(cx, top, screen_w, rows, seat_gap, row_gap, highlight, seed=7):
    rnd = random.Random(seed)
    parts = []
    half = screen_w / 2
    parts.append(f'<path d="M{cx - half:.1f},{top + 30:.1f} L{cx + half:.1f},{top + 30:.1f} '
                 f'L{cx + half * 1.55:.1f},{top + 30 + rows * row_gap + 90:.1f} '
                 f'L{cx - half * 1.55:.1f},{top + 30 + rows * row_gap + 90:.1f} Z" fill="url(#beam)" opacity=".55"/>')
    parts.append(f'<path d="M{cx - half:.1f},{top + 22:.1f} Q{cx:.1f},{top - 4:.1f} {cx + half:.1f},{top + 22:.1f}" '
                 f'fill="none" stroke="{SOFT}" stroke-width="7" stroke-linecap="round" stroke-opacity=".95"/>')
    # Rows of seats on arcs centred above the screen, so each row curves towards it
    centre_y = top - 900
    for r in range(rows):
        radius = 900 + 150 + r * row_gap
        width = screen_w * (0.78 + r * 0.11)
        n = int(width // seat_gap)
        for i in range(n):
            x_off = (i - (n - 1) / 2) * seat_gap
            ang = math.asin(max(-1, min(1, x_off / radius)))
            x = cx + radius * math.sin(ang)
            y = centre_y + radius * math.cos(ang)
            if (r, i) in highlight or rnd.random() < 0.06:
                parts.append(dot(x, y, 7.5, ACCENT, 1, glow=26))
            else:
                parts.append(f'<rect x="{x - 8:.1f}" y="{y - 6:.1f}" width="16" height="12" rx="4" fill="none" '
                             f'stroke="{LINE}" stroke-opacity=".5" stroke-width="1.8"/>')
    return "".join(parts)


# ---------- Network ----------

def network(x0, y0, x1, y1, n, accents, seed=11, reach=230):
    """People as rings, joined to their near neighbours: the community as a network."""
    rnd = random.Random(seed)
    nodes = []
    while len(nodes) < n:
        p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
        if all(math.dist(p, q) > 70 for q in nodes):
            nodes.append(p)
    parts = []
    for i, a in enumerate(nodes):
        for b in nodes[i + 1:]:
            d = math.dist(a, b)
            if d < reach:
                parts.append(line(a[0], a[1], b[0], b[1], width=1.6, opacity=.45 * (1 - d / reach) + .08))
    for i, (x, y) in enumerate(nodes):
        parts.append(dot(x, y, 9, ACCENT, 1, glow=36) if i in accents else ring(x, y, r=9, width=2, opacity=.7))
    return "".join(parts)


# ---------- Compositions ----------

MOTION = (
    ".flight{animation:fly 9s linear infinite}"
    "@keyframes fly{to{stroke-dashoffset:-340}}"
    ".pulse{animation:pulse 3.2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"
    "@keyframes pulse{50%{opacity:.35}}"
    "@media (prefers-reduced-motion:reduce){.flight,.pulse{animation:none}}"
)


def court_scene(w, h, cx, cy, s, angle, arc=True, out_of_bounds=False, motion=False):
    L, W = 13.40 * s, 6.10 * s
    body = [f'<g transform="translate({cx},{cy}) rotate({angle}) translate({-L / 2:.1f},{-W / 2:.1f})">',
            badminton(s),
            players([(L * .17, W * .3), (L * .3, W * .74), (L * .7, W * .24), (L * .84, W * .68)], accent_index=1)]
    if arc:
        start = (L * .3, W * .74)
        end = (L * .9, W * .2) if not out_of_bounds else (L * 1.32, -W * .55)
        ctrl = (L * .58, -W * 1.05)
        d = f"M{start[0]:.1f},{start[1]:.1f} Q{ctrl[0]:.1f},{ctrl[1]:.1f} {end[0]:.1f},{end[1]:.1f}"
        body.append(dotted(d, cls="flight" if motion else ""))
        body.append(f'<g class="pulse">{dot(end[0], end[1], 8, SOFT, 1, glow=34)}</g>' if motion
                    else dot(end[0], end[1], 8, SOFT, 1, glow=34))
    body.append("</g>")
    return svg(w, h, "".join(body), MOTION if motion else "")


def padel_scene(w, h, cx, cy, s, angle):
    L, W = 20 * s, 10 * s
    d_ball = f"M{L * .22:.1f},{W * .7:.1f} L{L * .6:.1f},{W * .42:.1f} L{L * .99:.1f},{W * .15:.1f} L{L * .8:.1f},{W * .03:.1f}"
    body = (f'<g transform="translate({cx},{cy}) rotate({angle}) translate({-L / 2:.1f},{-W / 2:.1f})">'
            + padel(s)
            + players([(L * .2, W * .28), (L * .22, W * .72), (L * .78, W * .3), (L * .8, W * .7)], accent_index=1)
            + dotted(d_ball, width=4.5, gap=15)
            + dot(L * .8, W * .03, 7, SOFT, 1, glow=30)
            + "</g>")
    return svg(w, h, body)


def route_scene(w, h, pts, river_pts, closed=True):
    return svg(w, h, river(river_pts, width=w * .06) + route(pts, closed))


def cinema_scene(w, h, cx, top, screen_w, rows, highlight, seat_gap=34, row_gap=58):
    return svg(w, h, cinema(cx, top, screen_w, rows, seat_gap, row_gap, highlight))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {
        # Heroes, 1600 x 1000. The drawing sits right of centre, clear of the headline.
        "hero-home.svg": court_scene(1600, 1000, 1170, 440, 56, -16, motion=True),
        "hero-community.svg": cinema_scene(1600, 1000, 1200, 230, 500, 7, {(2, 6), (3, 9), (5, 4), (5, 5)}),
        "hero-activities.svg": padel_scene(1600, 1000, 1210, 470, 38, 14),
        "hero-join.svg": route_scene(1600, 1000,
                                     [(x + 80, 300 + (y - 215) * .72) for x, y in
                                      [(900, 700), (860, 560), (930, 430), (1060, 390), (1110, 250),
                                       (1270, 215), (1385, 300), (1350, 420), (1465, 520), (1425, 665),
                                       (1270, 715), (1100, 765)]],
                                     [(700, 900), (900, 790), (1150, 810), (1400, 740), (1700, 790)]),
        "hero-contact.svg": svg(1600, 1000, network(820, 120, 1560, 900, 34, {3, 9, 17, 26})),
        "hero-404.svg": court_scene(1600, 1000, 1040, 560, 54, -10, out_of_bounds=True),
        # Tiles, 800 x 920
        "tile-badminton.svg": court_scene(800, 920, 400, 470, 50, -64),
        "tile-padel.svg": padel_scene(800, 920, 400, 460, 36, 90),
        "tile-running.svg": route_scene(800, 920,
                                        [(230, 700), (180, 560), (250, 440), (360, 400), (400, 250),
                                         (540, 210), (640, 300), (610, 420), (690, 520), (650, 660),
                                         (520, 710), (370, 760)],
                                        [(-60, 880), (200, 820), (420, 860), (640, 790), (900, 840)]),
        "tile-screenings.svg": cinema_scene(800, 920, 400, 170, 420, 8, {(2, 5), (4, 9), (5, 3), (6, 10)},
                                            seat_gap=32, row_gap=62),
    }
    for name, text in files.items():
        (OUT / name).write_text(text)
        print(f"wrote assets/img/community/{name} ({len(text) // 1024} KB)")


if __name__ == "__main__":
    main()
