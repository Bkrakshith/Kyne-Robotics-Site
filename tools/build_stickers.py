#!/usr/bin/env python3
"""Write the stickers in assets/img/stickers/ and the sports-hall floor lines behind the heroes.

Every sticker is drawn in ink outlines and flat colour, then given a white die-cut edge by
stroking its silhouette. The lettering is Bungee (SIL Open Font License), stored as outlines
in tools/sticker_glyphs.json so the SVGs work as plain images.

    python3 tools/build_stickers.py
"""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img" / "stickers"
GLYPHS = json.loads((ROOT / "tools" / "sticker_glyphs.json").read_text())
MARK = re.search(r'class="brand__mark".*?<path fill-rule="evenodd" d="([^"]+)"',
                 (ROOT / "partials" / "header.html").read_text(), re.S).group(1)

INK = "#17131f"
CREAM = "#fffaf0"
LIME = "#d6f24b"
VIOLET = "#7c74ff"
CORAL = "#ff7d5c"
SKY = "#8fdcff"
BUTTER = "#ffd65c"

CAP = 720          # Bungee's cap height in 1000 units
EDGE = 26          # white die-cut border


def width(s, size, track=0):
    return sum(GLYPHS[c][0] for c in s) * size / 1000 + track * (len(s) - 1)


def text(s, cx, y, size, fill=INK, track=0):
    """Lettering centred on cx with its baseline at y."""
    x, k, out = cx - width(s, size, track) / 2, size / 1000, []
    for c in s:
        adv, d = GLYPHS[c]
        if d:
            out.append(f'<path transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" d="{d}"/>')
        x += adv * k + track
    return f'<g fill="{fill}">{"".join(out)}</g>'


def arc_text(s, cx, cy, r, size, mid, fill=INK, track=0, inside=False):
    """Lettering on a circle, centred on the angle mid (degrees, 0 at the top)."""
    k, total, out = size / 1000, width(s, size, track), []
    sign = -1 if inside else 1
    pos = -total / 2
    for c in s:
        adv, d = GLYPHS[c]
        a = math.radians(mid) + sign * (pos + adv * k / 2) / r
        x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        rot = math.degrees(a) + (180 if inside else 0)
        if d:
            out.append(f'<path transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) '
                       f'scale({k:.4f}) translate({-adv / 2:.0f} 0)" d="{d}"/>')
        pos += adv * k + track
    return f'<g fill="{fill}">{"".join(out)}</g>'


def shape(d, fill, w=9):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def stroke(d, w=6, color=INK, opacity=1):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-opacity="{opacity}" '
            f'stroke-linejoin="round" stroke-linecap="round"/>')


def rrect(x, y, w, h, r):
    return (f"M{x + r},{y}h{w - 2 * r}a{r},{r} 0 0 1 {r},{r}v{h - 2 * r}a{r},{r} 0 0 1 {-r},{r}"
            f"h{-(w - 2 * r)}a{r},{r} 0 0 1 {-r},{-r}v{-(h - 2 * r)}a{r},{r} 0 0 1 {r},{-r}z")


def circle(cx, cy, r):
    return f"M{cx - r},{cy}a{r},{r} 0 1 0 {2 * r},0a{r},{r} 0 1 0 {-2 * r},0z"


def polygon(cx, cy, r, n, turn=0.0):
    pts = [(cx + r * math.sin(2 * math.pi * i / n + turn), cy - r * math.cos(2 * math.pi * i / n + turn)) for i in range(n)]
    return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "z"


def sticker(w, h, silhouettes, body, turn=None):
    """silhouettes: the outer shapes that the white edge follows. turn: (angle, cx, cy)."""
    edge = "".join(f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="{2 * EDGE}" stroke-linejoin="round"/>' for d in silhouettes)
    spin = f' transform="rotate({turn[0]} {turn[1]} {turn[2]})"' if turn else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f"<g{spin}>{edge}{body}</g></svg>\n")


# ---------- The set ----------

def nut():
    """A hex nut with the Kyne robot in the middle."""
    hexa = polygon(230, 230, 196, 6, math.pi / 6)
    body = (shape(hexa, LIME, 10) + shape(circle(230, 230, 104), CREAM, 8)
            + f'<g transform="translate(230 226) scale(.21) translate(-357 -340)" fill="{INK}"><path fill-rule="evenodd" d="{MARK}"/></g>'
            + arc_text("BUILT ROBOTS", 230, 230, 124, 31, 0, track=1)
            + arc_text("ALL WEEK", 230, 230, 146, 31, 180, track=1, inside=True))
    return sticker(460, 460, [hexa], body)


def shuttle():
    skirt = "M150,60 L330,60 L276,246 L204,246 z"
    top = "M150,60 q15,-34 36,0 q18,-36 36,0 q18,-36 36,0 q18,-36 36,0 q18,-34 36,0 L276,246 L204,246 z"
    cork = "M200,240 h80 v26 a40,40 0 0 1 -80,0 z"
    plate = rrect(66, 318, 348, 92, 24)
    lines = "".join(stroke(f"M{x0},{64} L{x1},{244}", 5, VIOLET) for x0, x1 in ((186, 219), (222, 233), (258, 247), (294, 261)))
    body = (shape(top, CREAM) + lines + stroke("M163,108 L317,108 M178,160 L302,160", 6, VIOLET)
            + shape(cork, CORAL) + stroke("M200,262 h80", 8)
            + shape(plate, LIME) + text("DOUBLES", 240, 385, 58))
    return sticker(480, 460, [top, skirt, cork, plate, "M206,262 h68 v80 h-68 z"], body)


def racket():
    head = "M232,34 C330,34 366,112 356,186 C348,246 306,284 262,300 L202,300 C158,284 116,246 108,186 C98,112 134,34 232,34 z"
    grip = rrect(204, 292, 56, 134, 16)
    ball = circle(388, 330, 48)
    holes = "".join(f'<circle cx="{232 + dx * 34}" cy="{140 + dy * 32}" r="8" fill="{INK}"/>'
                    for dy in range(-2, 3) for dx in range(-2, 3) if abs(dx) + abs(dy) < 4 and dy != 0)
    body = (shape(head, VIOLET) + holes + shape("M206,300 L232,252 L258,300 z", CREAM, 7)
            + shape(grip, CORAL) + stroke("M206,330 l52,-14 M206,360 l52,-14 M206,390 l52,-14", 6)
            + shape(rrect(88, 108, 288, 66, 16), CREAM) + text("PADEL", 232, 160, 62)
            + shape(ball, LIME) + stroke("M352,300 q28,30 4,64 M424,300 q-28,30 -4,64", 6, CREAM))
    return sticker(480, 460, [head, grip, ball, rrect(88, 108, 288, 66, 16), "M250,300 h110 v50 h-110 z"], body, (10, 240, 230))


def bib():
    card = rrect(48, 52, 384, 296, 22)
    pins = "".join(shape(circle(x, y, 9), "#fff", 6) for x in (76, 404) for y in (80, 320))
    body = (shape(card, CREAM) + f'<path d="M48,130 v-56 a22,22 0 0 1 22,-22 h340 a22,22 0 0 1 22,22 v56 z" fill="{CORAL}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            + text("GROUP RUN", 240, 108, 42) + text("2027", 240, 250, 122)
            + text("ANY PACE", 240, 322, 38, VIOLET) + pins)
    return sticker(480, 400, [card], body)


def popcorn():
    box = "M104,196 L376,196 L340,408 L140,408 z"
    puffs = [(128, 164, 40), (186, 128, 46), (250, 112, 50), (314, 134, 44), (358, 170, 36), (220, 170, 44), (288, 174, 44), (160, 182, 34)]
    stripes = "".join(f'<path d="M{104 + 54.4 * i:.1f},196 L{158.4 + 54.4 * i:.1f},196 L{180 + 40 * i:.1f},408 L{140 + 40 * i:.1f},408 z" fill="{CORAL}"/>'
                      for i in (0, 2, 4))
    plate = rrect(72, 252, 336, 82, 18)
    body = ("".join(shape(circle(x, y, r), BUTTER if i % 2 else CREAM, 8) for i, (x, y, r) in enumerate(puffs))
            + f'<path d="{box}" fill="{CREAM}"/>' + stripes + stroke(box, 9)
            + shape(plate, VIOLET) + text("FILM NIGHT", 240, 309, 43, CREAM))
    return sticker(480, 460, [box, plate] + [circle(x, y, r) for x, y, r in puffs], body)


def signpost():
    pole = rrect(222, 40, 30, 372, 10)
    a = "M84,84 H404 a10,10 0 0 1 10,10 V160 a10,10 0 0 1 -10,10 H84 L40,127 z"
    b = "M86,204 H420 L464,247 L420,290 H86 a10,10 0 0 1 -10,-10 V214 a10,10 0 0 1 10,-10 z"
    body = (shape(pole, CREAM) + shape(a, LIME) + text("LONDON", 242, 148, 60)
            + shape(b, VIOLET) + text("MANCHESTER", 254, 262, 42, CREAM)
            + shape(rrect(150, 322, 174, 58, 14), CORAL) + text("2027", 237, 366, 50))
    return sticker(504, 450, [pole, a, b, rrect(150, 322, 174, 58, 14)], body)


def decks():
    octo = polygon(230, 230, 204, 8, math.pi / 8)
    inner = polygon(230, 230, 180, 8, math.pi / 8)
    body = (shape(octo, CORAL, 10) + stroke(inner, 6, CREAM)
            + text("LEAVE", 230, 162, 54, CREAM) + text("THE DECK", 230, 245, 53, INK) + text("AT HOME", 230, 322, 54, CREAM))
    return sticker(460, 460, [octo], body)


def battery():
    case = rrect(40, 70, 372, 168, 34)
    tip = rrect(400, 122, 48, 64, 14)
    plate = rrect(74, 262, 336, 72, 18)
    cells = "".join(shape(rrect(66 + i * 82, 98, 66, 112, 12), LIME if i < 3 else "#ece7dc", 7) for i in range(4))
    body = (shape(tip, VIOLET) + shape(case, CREAM) + cells
            + shape(plate, SKY) + text("RECHARGING", 242, 312, 40))
    return sticker(490, 380, [case, tip, plate, rrect(100, 220, 280, 60, 4)], body)


# ---------- Floor lines ----------

def floor():
    """Overlapping court markings, as on a shared sports-hall floor. Transparent, for use over any ground."""
    def ln(d, color, w):
        return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"/>'
    body = (f'<g transform="rotate(-14 800 450)">'
            # left: a three-point arc and key
            + ln("M-300,-40 H20 A330,330 0 0 1 20,620 H-300", VIOLET, 26)
            + ln("M-300,150 H190 V430 H-300 M190,150 A140,140 0 0 1 190,430", LIME, 9)
            + ln("M-300,760 H420 V1200", CORAL, 9)
            # right: a centre circle on a halfway line, a court corner
            + ln("M1490,-400 V1400", VIOLET, 26) + ln(circle(1490, 560, 250), VIOLET, 26)
            + ln("M1230,-400 V190 H2000 M1310,-400 V110 H2000", LIME, 9)
            + ln("M1160,1300 V800 H2000", CORAL, 9)
            + "</g>")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" '
            f'preserveAspectRatio="xMidYMid slice">{body}</svg>\n')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    art = {"nut": nut, "shuttle": shuttle, "racket": racket, "bib": bib, "popcorn": popcorn,
           "signpost": signpost, "deck": decks, "battery": battery}
    for name, draw in art.items():
        (OUT / f"{name}.svg").write_text(draw())
    (ROOT / "assets" / "img" / "floor-lines.svg").write_text(floor())
    print(f"wrote {len(art)} stickers and floor-lines.svg")


if __name__ == "__main__":
    main()
