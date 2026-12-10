#!/usr/bin/env python3
"""Pixel-art SVGs for the profile README. Regenerate with: python3 scripts/build.py"""

import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

INK = "#0b0820"
PANEL = "#0d0922"
PANEL2 = "#1a1238"
LINE = "#2b2160"
MUTED = "#a99bd6"
WHITE = "#f4efff"
PINK = "#ff3ea5"
CYAN = "#2de2e6"
YELLOW = "#ffd166"
ORANGE = "#ff8a3d"
LIME = "#a6f04a"
VIOLET = "#b18cff"
GREEN = "#7cffb2"

# ---------------------------------------------------------------- fonts

BIG_SRC = """
A .###. #...# #...# ##### #...# #...# #...#
B ####. #...# #...# ####. #...# #...# ####.
C .###. #...# #.... #.... #.... #...# .###.
D ####. #...# #...# #...# #...# #...# ####.
E ##### #.... #.... ####. #.... #.... #####
F ##### #.... #.... ####. #.... #.... #....
G .###. #...# #.... #.### #...# #...# .####
H #...# #...# #...# ##### #...# #...# #...#
I .###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.
J ..### ...#. ...#. ...#. ...#. #..#. .##..
K #...# #..#. #.#.. ##... #.#.. #..#. #...#
L #.... #.... #.... #.... #.... #.... #####
M #...# ##.## #.#.# #.#.# #...# #...# #...#
N #...# #...# ##..# #.#.# #..## #...# #...#
O .###. #...# #...# #...# #...# #...# .###.
P ####. #...# #...# ####. #.... #.... #....
Q .###. #...# #...# #...# #.#.# #..#. .##.#
R ####. #...# #...# ####. #.#.. #..#. #...#
S .#### #.... #.... .###. ....# ....# ####.
T ##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..
U #...# #...# #...# #...# #...# #...# .###.
V #...# #...# #...# #...# #...# .#.#. ..#..
W #...# #...# #...# #.#.# #.#.# #.#.# .#.#.
X #...# #...# .#.#. ..#.. .#.#. #...# #...#
Y #...# #...# .#.#. ..#.. ..#.. ..#.. ..#..
Z ##### ....# ...#. ..#.. .#... #.... #####
0 .###. #...# #..## #.#.# ##..# #...# .###.
1 ..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.
2 .###. #...# ....# ...#. ..#.. .#... #####
3 ####. ....# ....# .###. ....# ....# ####.
4 ...#. ..##. .#.#. #..#. ##### ...#. ...#.
5 ##### #.... ####. ....# ....# #...# .###.
6 ..##. .#... #.... ####. #...# #...# .###.
7 ##### ....# ...#. ..#.. .#... .#... .#...
8 .###. #...# #...# .###. #...# #...# .###.
9 .###. #...# #...# .#### ....# ...#. .##..
. . . . . . . #
, .. .. .. .. .. .# #.
: . . # . . # .
- .... .... .... #### .... .... ....
+ ..... ..#.. ..#.. ##### ..#.. ..#.. .....
% ##..# ##..# ...#. ..#.. .#... #..## #..##
& .##.. #..#. #.#.. .#... #.#.# #..#. .##.#
/ ....# ....# ...#. ..#.. .#... #.... #....
! # # # # # . #
? .###. #...# ....# ...#. ..#.. ..... ..#..
' # # . . . . .
· . . . # . . .
▶ #... ##.. ###. #### ###. ##.. #...
▼ ..... ..... ##### .###. ..#.. ..... .....
@ .###. #...# #.### #.#.# #.### #.... .###.
( .# #. #. #. #. #. .#
) #. .# .# .# .# .# #.
> #... .#.. ..#. ...# ..#. .#.. #...
_ ..... ..... ..... ..... ..... ..... #####
$ ..#.. .#### #.#.. .###. ..#.# ####. ..#..
"""

SMALL_SRC = """
A .#. #.# ### #.# #.#
B ##. #.# ##. #.# ##.
C .## #.. #.. #.. .##
D ##. #.# #.# #.# ##.
E ### #.. ##. #.. ###
F ### #.. ##. #.. #..
G .## #.. #.# #.# .##
H #.# #.# ### #.# #.#
I ### .#. .#. .#. ###
J ..# ..# ..# #.# .#.
K #.# #.# ##. #.# #.#
L #.. #.. #.. #.. ###
M #...# ##.## #.#.# #...# #...#
N #..# ##.# #.## #..# #..#
O .#. #.# #.# #.# .#.
P ##. #.# ##. #.. #..
Q .#. #.# #.# ##. .##
R ##. #.# ##. #.# #.#
S .## #.. .#. ..# ##.
T ### .#. .#. .#. .#.
U #.# #.# #.# #.# ###
V #.# #.# #.# #.# .#.
W #...# #...# #.#.# ##.## #...#
X #.# #.# .#. #.# #.#
Y #.# #.# .#. .#. .#.
Z ### ..# .#. #.. ###
0 ### #.# #.# #.# ###
1 .#. ##. .#. .#. ###
2 ##. ..# .#. #.. ###
3 ##. ..# .#. ..# ##.
4 #.# #.# ### ..# ..#
5 ### #.. ##. ..# ##.
6 .## #.. ### #.# ###
7 ### ..# .#. .#. .#.
8 ### #.# ### #.# ###
9 ### #.# ### ..# ##.
. . . . . #
, . . . # #
- ... ... ### ... ...
+ ... .#. ### .#. ...
% #.# ..# .#. #.. #.#
& .#. #.# .#. #.# .##
/ ..# ..# .#. #.. #..
: . # . # .
· . . # . .
' # # . . .
! # # # . #
? ##. ..# .#. ... .#.
( .# #. #. #. .#
) #. .# .# .# #.
> #.. .#. ..# .#. #..
▶ #.. ##. ### ##. #..
"""


def parse_font(src, space):
    font = {" ": ([space] * len(src.strip().splitlines()[0].split()[1:]), 0)}
    for line in src.strip().splitlines():
        ch, *rows = line.split()
        font[ch] = (rows, 0)
    return font


BIG = parse_font(BIG_SRC, "...")
SMALL = parse_font(SMALL_SRC, "..")
for base, acc in zip("AEIOU", "ÁÉÍÓÚ"):
    BIG[acc] = (["...#.", "..#..", "....."] + BIG[base][0], -3)
    SMALL[acc] = SMALL[base]


def glyph(font, ch):
    return font.get(ch) or font.get(ch.upper()) or font["?"]


def text_w(s, font=BIG, scale=1, gap=1):
    return sum((len(glyph(font, ch)[0][0]) + gap) * scale for ch in s) - gap * scale


# ---------------------------------------------------------------- drawing


class Layer:
    def __init__(self, cls=None, alpha=None):
        self.cls, self.alpha, self.px = cls, alpha, {}

    def dot(self, x, y, c):
        self.px[(x, y)] = c

    def rect(self, x, y, w, h, c):
        for j in range(h):
            for i in range(w):
                self.px[(x + i, y + j)] = c

    def sprite(self, rows, x, y, pal, scale=1):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in pal:
                    self.rect(x + i * scale, y + j * scale, scale, scale, pal[ch])

    def line(self, x0, y0, x1, y1, c, w=1):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            self.rect(x0, y0, w, w, c)
            if x0 == x1 and y0 == y1:
                return
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def text(self, s, x, y, color, font=BIG, scale=1, gap=1):
        cx = x
        for ch in s:
            rows, yoff = glyph(font, ch)
            for j, row in enumerate(rows):
                c = color(j + yoff) if callable(color) else color
                for i, p in enumerate(row):
                    if p == "#":
                        self.rect(cx + i * scale, y + (j + yoff) * scale, scale, scale, c)
            cx += (len(rows[0]) + gap) * scale
        return cx - x - gap * scale

    def svg(self):
        if not self.px:
            return ""
        by_color = {}
        for (x, y), c in self.px.items():
            by_color.setdefault(c, {}).setdefault(y, []).append(x)
        paths = []
        op = f' fill-opacity="{self.alpha}"' if self.alpha else ""
        for c, rows in by_color.items():
            d = []
            for y in sorted(rows):
                xs = sorted(rows[y])
                start = prev = xs[0]
                for x in xs[1:] + [None]:
                    if x is not None and x == prev + 1:
                        prev = x
                        continue
                    n = prev - start + 1
                    d.append(f"M{start} {y}h{n}v1h-{n}z")
                    if x is not None:
                        start = prev = x
            paths.append(f'<path fill="{c}"{op} d="{"".join(d)}"/>')
        cls = f' class="{self.cls}"' if self.cls else ""
        return f"<g{cls}>{''.join(paths)}</g>"


class Scene:
    def __init__(self, w, h, scale):
        self.w, self.h, self.scale = w, h, scale
        self.layers, self.css, self.n = [], [], 0

    def layer(self, alpha=None):
        layer = Layer(None, alpha)
        self.layers.append(layer)
        return layer

    def frames(self, n, dur, delay=0.0, alpha=None):
        """n layers that take turns being visible; only frame 0 shows with reduced motion."""
        self.n += 1
        p = f"a{self.n}"
        out = []
        for k in range(n):
            a, b = 100 * k / n, 100 * (k + 1) / n
            kf = ("" if k == 0 else "0%{opacity:0}") + f"{a:.4g}%{{opacity:1}}"
            kf += f"{b:.4g}%{{opacity:0}}" if k < n - 1 else ""
            hidden = "opacity:0;" if k else ""
            self.css.append(
                f"@keyframes {p}{k}{{{kf}}}.{p}{k}{{{hidden}animation:{p}{k} {dur}s steps(1) infinite {-delay:.3g}s}}"
            )
            layer = Layer(f"{p}{k}", alpha)
            self.layers.append(layer)
            out.append(layer)
        return out

    def blink(self, dur, low=0.0, delay=0.0):
        self.n += 1
        p = f"a{self.n}"
        self.css.append(
            f"@keyframes {p}{{50%{{opacity:{low}}}}}.{p}{{animation:{p} {dur}s steps(1) infinite {-delay:.3g}s}}"
        )
        layer = Layer(p)
        self.layers.append(layer)
        return layer

    def save(self, name, label, radius=0, size=None):
        w, h = size or (self.w * self.scale, self.h * self.scale)
        css = "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        body = "".join(layer.svg() for layer in self.layers)
        clip = ""
        if radius:
            clip = f'<defs><clipPath id="c"><rect width="{self.w}" height="{self.h}" rx="{radius}"/></clipPath></defs>'
            body = f'<g clip-path="url(#c)">{body}</g>'
        label = escape(label, {'"': "&quot;"})
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}" shape-rendering="crispEdges"><title>{label}</title>'
            f"<style>{css}</style>{clip}{body}</svg>"
        )
        (OUT / f"{name}.svg").write_text(svg)
        return svg


def panel(layer, x, y, w, h, fill, border=None):
    """Box with pixel-rounded corners."""
    for j in range(h):
        for i in range(w):
            corner_x, corner_y = i in (0, w - 1), j in (0, h - 1)
            if corner_x and corner_y:
                continue
            near_x, near_y = i in (0, 1, w - 2, w - 1), j in (0, 1, h - 2, h - 1)
            edge = corner_x or corner_y or (near_x and near_y)
            layer.dot(x + i, y + j, border if border and edge else fill)


def gradient(layer, bands, w, y_end):
    """Horizontal color bands with a dithered seam between each pair."""
    for n, (y0, c) in enumerate(bands):
        y1 = bands[n + 1][0] if n + 1 < len(bands) else y_end
        prev = bands[n - 1][1] if n else c
        for y in range(y0, y1):
            for x in range(w):
                col = c
                if n and y == y0:
                    col = c if (x + y) % 2 else prev
                elif n and y == y0 + 1:
                    col = prev if (x + 2 * (y % 2)) % 4 == 0 else c
                layer.dot(x, y, col)


def centered(layer, s, y, color, w, font=BIG, scale=1, gap=1):
    x = (w - text_w(s, font, scale, gap)) // 2
    layer.text(s, x, y, color, font, scale, gap)
    return x


# ---------------------------------------------------------------- characters

BOT_UP = [
    "......y......",
    "......a......",
    ".b.kkkkkkkk.b",
    ".b.kbbbbbbk.b",
    ".b.kbwwwwbk.b",
    ".b.kbewewbk.b",
    ".b.kbwwwwbk.b",
    ".b.kbbbbbbk.b",
    ".bbkkkkkkkkbb",
    "...kdbbbbdk..",
    "...kbbbbbbk..",
    "...kdbbbbdk..",
    "....kk..kk...",
    "....kk..kk...",
]
BOT_DOWN = [
    "......y......",
    "......a......",
    "...kkkkkkkk..",
    "...kbbbbbbk..",
    "...kbwwwwbk..",
    "...kbewewbk..",
    "...kbwwwwbk..",
    "...kbbbbbbk..",
    "...kkkkkkkk..",
    ".bbkdbbbbdkbb",
    ".b.kbbbbbbk.b",
    "...kdbbbbdk..",
    "...kk....kk..",
]


def bot_palette(body, dark):
    return {"k": INK, "b": body, "d": dark, "w": "#1a1033", "e": "#7ff9ff", "a": "#c9b8ff", "y": YELLOW}


# ---------------------------------------------------------------- hero


def palm(s, base, ctrl, crown, delay, dark=None):
    """Palm tree with swaying fronds; `dark` turns it into a single-color silhouette."""
    tone = (lambda c: dark) if dark else (lambda c: c)
    trunk = s.layer()
    for i in range(81):
        t = i / 80
        x = (1 - t) ** 2 * base[0] + 2 * (1 - t) * t * ctrl[0] + t * t * crown[0]
        y = (1 - t) ** 2 * base[1] + 2 * (1 - t) * t * ctrl[1] + t * t * crown[1]
        xi, yi = round(x), round(y)
        w = 4 if t < 0.35 else 3
        for dx in range(w):
            c = "#523560" if dx == 0 else ("#3a2442" if (yi // 3) % 2 else "#2a1933")
            trunk.dot(xi - w // 2 + dx, yi, tone(c))
    for cx, cy in ((-2, 1), (1, 2), (-1, 3)):
        trunk.rect(crown[0] + cx, crown[1] + cy, 2, 2, tone("#2a1933"))
    fronds = [(-24, -5, 15), (-17, -12, 11), (-6, -14, 7), (6, -14, 7), (17, -12, 11), (24, -5, 15), (-13, 1, 10), (13, 1, 10)]
    for k, layer in enumerate(s.frames(2, 1.6, delay)):
        for dx, dy, droop in fronds:
            sway = 1 if k else 0
            n = max(abs(dx), abs(dy)) * 2
            for i in range(n + 1):
                t = i / n
                x = round(crown[0] + dx * t)
                y = round(crown[1] + dy * t + (droop + 1.6 * sway) * t * t)
                layer.dot(x, y, tone("#23946c"))
                layer.dot(x, y + 1, tone("#11553f"))
                if t < 0.65:
                    layer.dot(x, y + 2, tone("#0b3a2f"))
                if i % 2 == 0 and 0.15 < t < 0.97:
                    for k2 in range(2 if t < 0.75 else 1):
                        layer.dot(x, y + 2 + k2 + (1 if t < 0.65 else 0), tone("#11553f"))


def hero():
    W, H, HZ = 300, 135, 94
    s = Scene(W, H, 4)
    rnd = random.Random(26)

    sky = s.layer()
    gradient(sky, [(0, "#06041a"), (14, "#0a0722"), (28, "#0f0a2c"), (40, "#160d38"), (52, "#1f1045"),
                   (63, "#2c1352"), (73, "#3f175f"), (82, "#5a1d6c"), (89, "#7a2575")], W, HZ)

    stars = s.layer()
    twinkles = [s.blink(d, 0.15, rnd.random() * d) for d in (2.3, 3.1, 4.3)]
    for _ in range(90):
        x, y = rnd.randrange(2, W - 2), rnd.randrange(1, HZ - 10)
        if 270 <= x <= 298 and 34 <= y <= 60:
            continue
        c = rnd.choice(["#ffffff", "#d9ccff", "#ffc6e8", "#a9ecff", "#ffffff"])
        (rnd.choice(twinkles) if rnd.random() < 0.4 else stars).dot(x, y, c)
    for x, y in ((12, 46), (58, 8), (266, 8), (246, 70), (96, 86), (184, 80)):
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            stars.dot(x + dx, y + dy, "#9f8cff")
        stars.dot(x, y, "#ffffff")

    moon = s.layer()
    mx, my, r = 283, 47, 7
    for y in range(my - r - 5, my + r + 6):
        for x in range(mx - r - 5, mx + r + 6):
            d2 = (x - mx) ** 2 + (y - my) ** 2
            if d2 <= r * r + r:
                cut = (x - mx + 3) ** 2 + (y - my + 2) ** 2
                if cut <= (r - 1) ** 2 + r:
                    moon.dot(x, y, "#1d1350")
                elif cut <= (r + 1) ** 2 + r:
                    moon.dot(x, y, "#f2c96e")
                else:
                    moon.dot(x, y, "#fff1c1")
            elif d2 <= (r + 4) ** 2 and (x + y) % 2 == 0:
                moon.dot(x, y, "#231656")

    # Cancún hotel zone on the horizon
    city, win, win_blink = s.layer(), s.layer(), s.blink(3.7, 0.2)
    for x, x_end in ((46, 112), (190, 252)):
        while x < x_end:
            w, h = rnd.choice([5, 6, 7, 8, 9]), rnd.randrange(5, 15)
            city.rect(x, HZ - h, w, h, "#24103f")
            for wy in range(HZ - h + 2, HZ - 1, 2):
                for wx in range(x + 1, x + w - 1, 2):
                    if rnd.random() < 0.3:
                        (win_blink if rnd.random() < 0.25 else win).dot(wx, wy, rnd.choice(["#ffcf70", "#c79bff", "#ff9ccf"]))
            x += w + rnd.choice([0, 1, 1, 2])

    L, R = (124, 98), (176, 98)
    beams = [
        [(L, (18, -1)), (L, (94, -1)), (R, (206, -1)), (R, (284, -1))],
        [(L, (-1, 22)), (L, (66, -1)), (R, (234, -1)), (R, (301, 22))],
        [(L, (44, -1)), (L, (116, -1)), (R, (184, -1)), (R, (256, -1))],
    ]
    for layer, frame in zip(s.frames(3, 1.5, alpha=0.4), beams):
        for (ox, oy), (tx, ty) in frame:
            layer.line(ox, oy, tx, ty, PINK if ox < 150 else CYAN)

    sea = s.layer()
    for y in range(HZ, 111):
        for x in range(W):
            c = "#100c3c"
            if y == HZ:
                c = "#c2378a"
            elif y == HZ + 1:
                c = "#3a1a6a" if x % 2 else "#100c3c"
            sea.dot(x, y, c)
    for _ in range(46):
        x, y, n = rnd.randrange(0, W), rnd.randrange(HZ + 3, 110), rnd.randrange(3, 10)
        sea.rect(x, y, n, 1, rnd.choice(["#221c64", "#2d2680"]))
    for layer in s.frames(3, 1.5):
        for y in range(HZ + 2, 111, 2):
            hw = 2 + (y - HZ) // 3
            for _ in range(2):
                x = rnd.randrange(mx - hw, mx + hw)
                layer.rect(x, y, rnd.randrange(2, 5), 1, rnd.choice(["#fff1c1", "#ffd98a", "#c7a8ff"]))

    sand = s.layer()
    for y in range(111, H):
        for x in range(W):
            c = "#2a1b40" if y < 126 else ("#24173a" if (x + y) % 2 or y > 129 else "#2a1b40")
            sand.dot(x, y, c)
    for _ in range(120):
        sand.dot(rnd.randrange(W), rnd.randrange(114, H), rnd.choice(["#36254f", "#1f1434"]))
    for k, layer in enumerate(s.frames(2, 1.8)):
        for x in range(W):
            y = 111 if ((x + 3 * k) // 5) % 2 else 112
            layer.dot(x, y, "#bff3ff" if (x + k) % 3 else "#6fcbe8")
            layer.dot(x, y + 1, "#3a2a5c")

    palm(s, (24, 136), (12, 100), (36, 62), 0)
    palm(s, (276, 136), (290, 100), (264, 64), 0.8)

    wire, bulbs = s.layer(), [s.blink(1.2, 0.3), s.blink(1.2, 0.3, 0.6)]
    x0, y0, x1, y1, sag = 40, 67, 262, 69, 9
    colors = [PINK, YELLOW, CYAN, ORANGE, LIME]
    for x in range(x0, x1 + 1):
        t = (x - x0) / (x1 - x0)
        y = round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t))
        wire.dot(x, y, "#3e2d6e")
        if (x - x0) % 9 == 5:
            n = (x - x0) // 9
            bulbs[n % 2].rect(x, y + 1, 2, 2, colors[n % len(colors)])
            bulbs[n % 2].dot(x, y + 1, "#ffffff")

    # DJ bot behind the booth
    dj_pal = bot_palette(PINK, "#b02a78")
    dj = s.layer()
    head = [
        "...hhhhahhhh...",
        "..hkkkkkkkkkh..",
        "..hkbbbbbbbkh..",
        ".hhkbwwwwwbkhh.",
        ".hhkbwewewbkhh.",
        ".hhkbwwwwwbkhh.",
        "...kbbbbbbbk...",
        "...kkkkkkkkk...",
    ]
    dj.sprite(["......y........"], 143, 82, dj_pal)
    dj.sprite(head, 143, 83, {**dj_pal, "h": CYAN})
    dj.sprite(["....kdbbbdk...."] * 9, 143, 91, dj_pal)
    for layer, (up_x, deck_x) in zip(s.frames(2, 0.9), ((160, 134), (140, 166))):
        hand = "#e8e0ff"
        for sx, ex, ey in ((147, deck_x if deck_x < 150 else up_x, 98 if deck_x < 150 else 85),
                           (153, deck_x if deck_x > 150 else up_x, 98 if deck_x > 150 else 85)):
            layer.line(sx, 92, ex, ey, PINK, 2)
            layer.rect(ex, ey, 2, 2, hand)

    booth = s.layer()
    booth.rect(114, 99, 72, 2, "#4a3a9a")
    booth.rect(114, 101, 72, 2, LINE)
    for cx in (129, 171):
        booth.rect(cx - 7, 96, 15, 3, "#1a1433")
        booth.rect(cx - 6, 95, 13, 1, "#6b5fb0")
        booth.rect(cx - 1, 96, 3, 1, PINK)
    booth.rect(142, 96, 16, 3, LINE)
    for i, c in enumerate([CYAN, YELLOW, PINK, LIME]):
        booth.dot(144 + i * 4, 97, c)
    booth.rect(116, 103, 68, 21, "#140d2e")
    booth.rect(116, 103, 68, 1, PINK)
    booth.rect(116, 104, 1, 20, "#7a2a8a")
    booth.rect(183, 104, 1, 20, "#7a2a8a")
    booth.rect(112, 124, 76, 2, "#1a1030")
    for layer in s.frames(4, 1.0):
        for b in range(14):
            h = rnd.randrange(3, 14)
            for j in range(h):
                c = CYAN if j < 6 else (YELLOW if j < h - 2 or h < 9 else PINK)
                layer.rect(122 + b * 4, 120 - j, 3, 1, c)

    crew = [(58, CYAN, "#1a9da0", 0.0), (84, ORANGE, "#c25a1c", 0.35),
            (204, LIME, "#6aa82a", 0.2), (230, VIOLET, "#7c5ac2", 0.5)]
    for x, body, dark, delay in crew:
        s.layer().rect(x + 2, 127, 10, 1, "#1a1030")
        pal = bot_palette(body, dark)
        up, down = s.frames(2, 0.7, delay)
        up.sprite(BOT_UP, x, 113, pal)
        down.sprite(BOT_DOWN, x, 114, pal)

    text = s.layer()
    live = s.blink(1.4, 0.2)
    sub = "LIVE FROM CANCÚN · AI ENGINEER & TECH PM"
    sx = centered(text, sub, 3, YELLOW, W + 6)
    live.rect(sx - 6, 5, 3, 3, "#ff4d5e")

    title = "VICTOR VÁZQUEZ"
    tx = (W - text_w(title, scale=3)) // 2
    text.text(title, tx, 22, "#2b0b45", scale=3)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (0, 2), (1, 2), (-1, 2)):
        text.text(title, tx + dx, 19 + dy, PINK, scale=3)
    text.text(title, tx, 19, lambda j: "#fff5fb" if j < 4 else "#ffc2e2", scale=3)

    label = "TONIGHT'S SET"
    key_w = text_w("▶ PLAY") + 8
    box_w = key_w + text_w(label, scale=2) + 16
    bx = (W - box_w) // 2
    panel(text, bx, 46, box_w, 19, "#120a2a", YELLOW)
    panel(text, bx + 3, 49, key_w, 13, YELLOW, "#c98a1a")
    play = s.blink(1.0, 0.25)
    play.text("▶", bx + 7, 52, INK)
    text.text("PLAY", bx + 7 + text_w("▶ "), 52, INK)
    text.text(label, bx + key_w + 9, 49, WHITE, scale=2)

    s.save("hero", "Victor Vázquez, AI engineer and tech PM live from Cancún: AI agents run the decks at a beach club under a crescent moon. Click to see tonight's set.", radius=4)


# ---------------------------------------------------------------- footer


def last_call():
    W, H, HZ = 300, 84, 60
    s = Scene(W, H, 4)
    rnd = random.Random(7)
    sky = s.layer()
    gradient(sky, [(0, "#1d1045"), (12, "#2d1352"), (22, "#4a1a63"), (31, "#7a2570"), (39, "#ad3470"),
                   (46, "#e0506a"), (52, "#ff7b54"), (57, "#ffb15c")], W, HZ)
    sun = s.layer()
    cx, r = 150, 15
    for y in range(HZ - r, HZ):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - HZ) ** 2 <= r * r:
                gap = y > HZ - 9 and (HZ - y) % 3 == 0
                if not gap:
                    sun.dot(x, y, "#ffe08a" if y < HZ - 9 else "#ffc06a")
    sea = s.layer()
    for y in range(HZ, 72):
        for x in range(W):
            sea.dot(x, y, "#3a1a5a" if y > HZ else "#ffd27a")
    for layer in s.frames(3, 1.6):
        for y in range(HZ + 2, 72, 2):
            hw = 4 + (y - HZ)
            for _ in range(3):
                layer.rect(rnd.randrange(cx - hw, cx + hw), y, rnd.randrange(2, 6), 1, rnd.choice(["#ffd27a", "#ff9e6a"]))
    sand = s.layer()
    for y in range(72, H):
        for x in range(W):
            sand.dot(x, y, "#2a1b40" if y > 72 else "#ffd9a0")
    palm(s, (22, 88), (12, 66), (30, 44), 0, "#1a0b2e")
    palm(s, (278, 88), (290, 66), (270, 46), 0.8, "#1a0b2e")
    booth = s.layer()
    booth.rect(124, 70, 52, 12, "#1a0b2e")
    booth.rect(122, 68, 56, 2, "#2a1440")
    booth.rect(124, 70, 52, 1, PINK)
    sleepy = bot_palette(PINK, "#b02a78")
    sleepy["e"] = "#1a1033"
    booth.sprite(BOT_DOWN[2:9], 143, 61, sleepy)
    for k, layer in enumerate(s.frames(3, 2.4)):
        for i in range(k + 1):
            layer.text("Z", 156 + i * 7, 54 - i * 7, "#fff5fb" if i == k else "#c9b8ff", BIG if i == 2 else SMALL)
    text = s.layer()
    tx = (W - text_w("LAST CALL", scale=3)) // 2
    text.text("LAST CALL", tx, 9, "#2b0b45", scale=3)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (0, 2)):
        text.text("LAST CALL", tx + dx, 6 + dy, PINK, scale=3)
    text.text("LAST CALL", tx, 6, "#fff5fb", scale=3)
    centered(text, "THANKS FOR SCROLLING · SEE YOU AT THE NEXT DEPLOY", 31, "#ffe3f2", W, SMALL)
    s.save("last-call", "Last call: sunrise over the Caribbean, the DJ bot sleeps on the decks. Thanks for scrolling, see you at the next deploy.", radius=4)


# ---------------------------------------------------------------- impact scoreboard


def stats():
    W, H, TW = 400, 76, 95
    s = Scene(W, H, 3)
    bg = s.layer()
    panel(bg, 0, 0, W, H, PANEL, LINE)
    tiles = [
        ("MANDALA GROUP", "+92%", "ONLINE SALES", "YEAR OVER YEAR", PINK),
        ("MANDALA GROUP", "40+", "REPOSITORIES", "ONE ENGINEER", CYAN),
        ("AMSTAR DMC", "+35%", "SEO VISIBILITY", "PER MONTH", YELLOW),
        ("MESHICO · DUBAI", "+15%", "RESERVATIONS", "CRM AUTOMATION", LIME),
    ]
    text = s.layer()
    for i, (org, value, l1, l2, c) in enumerate(tiles):
        x = 4 + i * (TW + 4)
        panel(bg, x, 4, TW, 68, "#130b33", "#2a1d5c")
        for b in range(0, TW - 8, 4):
            bg.rect(x + 4 + b, 43, 2, 1, "#2a1d5c")
        text.text(org, x + (TW - text_w(org, SMALL)) // 2, 9, MUTED, SMALL)
        vx = x + (TW - text_w(value, scale=3)) // 2
        text.text(value, vx + 1, 19, "#2b0b45", scale=3)
        text.text(value, vx, 17, c, scale=3)
        text.text(l1, x + (TW - text_w(l1)) // 2, 48, WHITE)
        text.text(l2, x + (TW - text_w(l2, SMALL)) // 2, 60, MUTED, SMALL)
    s.save("stats", "Impact: +92% online sales year over year at Mandala Group, 40+ repositories as one engineer, +35% monthly SEO visibility at Amstar DMC, +15% reservations in Dubai via CRM automation.", radius=0)


# ---------------------------------------------------------------- stack


STACK = [
    ("AI & AGENTS", PINK, ["CLAUDE CODE", "CLAUDE API", "MCP", "CODEX", "CURSOR", "COPILOT", "OPENAI", "GROK", "V0", "ELEVENLABS"]),
    ("BUILD", CYAN, ["TYPESCRIPT", "NEXT.JS", "REACT", "TAILWIND", "SHADCN/UI", "NODE.JS", "EXPRESS", "NESTJS", "GO", "REMOTION"]),
    ("DATA & INFRA", YELLOW, ["POSTGRESQL", "SUPABASE", "SQLITE", "VERCEL", "HETZNER", "DOCKER", "PM2", "GITHUB ACTIONS", "GITHUB PROJECTS"]),
    ("GROWTH", LIME, ["SEO", "CRO", "GA4", "SEARCH CONSOLE", "META ADS", "GOOGLE ADS", "POWER BI", "SHEETS API", "WHATSAPP (BAILEYS)"]),
]


def stack():
    W = 400
    rows, y = [], 8
    for label, c, items in STACK:
        rows.append(("label", 8, y, label, c))
        y += 12
        x = 8
        for item in items:
            w = text_w(item) + 8
            if x + w > W - 8:
                x, y = 8, y + 15
            rows.append(("chip", x, y, item, c))
            x += w + 4
        y += 21
    H = y - 6
    s = Scene(W, H, 3)
    bg, text = s.layer(), s.layer()
    panel(bg, 0, 0, W, H, PANEL, LINE)
    for x, y0 in ((3, 3), (W - 5, 3), (3, H - 5), (W - 5, H - 5)):
        bg.rect(x, y0, 2, 2, "#3b3170")
    leds = s.blink(2.0, 0.3)
    for kind, x, y0, label, c in rows:
        if kind == "label":
            leds.rect(x, y0 + 2, 3, 3, c)
            text.text(label, x + 6, y0, c)
        else:
            w = text_w(label) + 8
            panel(bg, x, y0, w, 13, PANEL2, "#3b3170")
            text.text(label, x + 4, y0 + 3, WHITE)
    s.save("stack", "The rig. AI and agents: " + ", ".join(STACK[0][2]) + ". Build: " + ", ".join(STACK[1][2])
           + ". Data and infra: " + ", ".join(STACK[2][2]) + ". Growth: " + ", ".join(STACK[3][2]) + ".", radius=0)


# ---------------------------------------------------------------- project cards


def ill_terminal(s, base, ox, oy):
    panel(base, ox + 2, oy + 4, 34, 24, "#07051a", "#4a3a9a")
    base.rect(ox + 3, oy + 5, 32, 3, LINE)
    for i, c in enumerate(("#ff5f6d", YELLOW, GREEN)):
        base.dot(ox + 5 + i * 3, oy + 6, c)
    base.text(">", ox + 5, oy + 10, PINK, SMALL)
    for j, n in enumerate((14, 9, 18)):
        base.rect(ox + 10, oy + 11 + j * 4, n, 1, [GREEN, CYAN, VIOLET][j])
    s.blink(1.0).rect(ox + 5, oy + 22, 3, 4, WHITE)
    pal = bot_palette(CYAN, "#1a9da0")
    base.sprite(BOT_UP[:9], ox + 33, oy + 14, pal)


def ill_colosseum(s, base, ox, oy):
    stone, shade, hole = "#e9c99b", "#c9a46b", "#3b2140"
    for x in range(ox + 2, ox + 46):
        top = oy + 8 + (0 if x < ox + 32 else min(6, (x - ox - 32) // 2))
        for y in range(top, oy + 30):
            base.dot(x, y, shade if y in (oy + 17, oy + 29) else stone)
    for row_y, h in ((oy + 10, 6), (oy + 20, 8)):
        for x in range(ox + 4, ox + 44, 6):
            if row_y == oy + 10 and x > ox + 34:
                continue
            base.rect(x, row_y + 1, 3, h - 1, hole)
            base.rect(x + 1, row_y, 1, 1, hole)
    trophy = s.blink(1.6, 0.3)
    trophy.sprite(["..y..", ".yyy.", "yyyyy", ".yyy.", "y...y"], ox + 21, oy + 1, {"y": YELLOW})


def ill_hotel(s, base, ox, oy):
    base.rect(ox + 6, oy + 6, 18, 24, LINE)
    base.rect(ox + 6, oy + 6, 18, 1, "#4a3a9a")
    win = s.blink(2.2, 0.2)
    rnd = random.Random(3)
    for y in range(oy + 9, oy + 28, 3):
        for x in range(ox + 8, ox + 22, 3):
            (win if rnd.random() < 0.2 else base).rect(x, y, 2, 2, YELLOW if rnd.random() < 0.65 else "#4a3a9a")
    base.text("H", ox + 13, oy + 1, PINK, SMALL)
    pts = [(28, 26), (32, 22), (35, 24), (39, 16), (42, 18), (46, 9)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        base.line(ox + x0, oy + y0, ox + x1, oy + y1, CYAN)
    base.sprite(["..c..", ".ccc.", "c.c.c"], ox + 44, oy + 5, {"c": CYAN})
    panel(base, ox + 26, oy + 4, 11, 9, YELLOW, "#c98a1a")
    base.text("$", ox + 29, oy + 5, INK)


def ill_stage(s, base, ox, oy):
    for layer, frame in zip(s.frames(2, 0.8, alpha=0.5), (((14, 30), (34, 30)), ((8, 30), (40, 30)))):
        for (sx, ex), c in zip(((ox + 16, ox + frame[0][0]), (ox + 32, ox + frame[1][0])), (PINK, CYAN)):
            layer.line(sx, oy + 6, ex, oy + 26, c)
    base.rect(ox + 6, oy + 4, 36, 2, "#6b5fb0")
    for x in range(ox + 6, ox + 42, 3):
        base.dot(x, oy + 6, "#4a3a9a")
    base.rect(ox + 6, oy + 4, 2, 22, "#6b5fb0")
    base.rect(ox + 40, oy + 4, 2, 22, "#6b5fb0")
    for x in (ox + 1, ox + 43):
        base.rect(x, oy + 14, 5, 12, "#1a1433")
        base.rect(x + 1, oy + 16, 3, 3, "#4a3a9a")
        base.rect(x + 1, oy + 21, 3, 3, "#4a3a9a")
    base.rect(ox + 4, oy + 26, 40, 3, LINE)
    for x in range(ox + 4, ox + 44, 4):
        base.rect(x, oy + 29, 3, 2, "#1a1030")
        base.rect(x + 1, oy + 28, 1, 1, "#1a1030")


def ill_goal(s, base, ox, oy):
    base.rect(ox + 4, oy + 6, 34, 2, WHITE)
    base.rect(ox + 4, oy + 6, 2, 22, WHITE)
    base.rect(ox + 36, oy + 6, 2, 22, WHITE)
    for y in range(oy + 8, oy + 28):
        for x in range(ox + 6, ox + 36):
            if (x + y) % 3 == 0:
                base.dot(x, y, "#4a3f8a")
    base.rect(ox, oy + 28, 48, 3, "#1d7a5c")
    ball = ["..www..", ".wkwkw.", "wwwkwww", "wkwwwkw", "wwwkwww", ".wkwkw.", "..www.."]
    for layer, dy in zip(s.frames(2, 0.6), (21, 17)):
        layer.sprite(ball, ox + 38, oy + dy, {"w": WHITE, "k": INK})


def ill_esli(s, base, ox, oy):
    panel(base, ox + 6, oy + 4, 28, 24, YELLOW, "#c98a1a")
    gradient_box = [("#7fd3f7", 6), ("#c7a8ff", 6), ("#ff9ccf", 4)]
    y = oy + 6
    for c, n in gradient_box:
        base.rect(ox + 8, y, 24, n, c)
        y += n
    base.rect(ox + 8, oy + 22, 24, 4, "#1d7a5c")
    base.rect(ox + 24, oy + 8, 4, 4, "#fff1c1")
    for x, y in ((ox + 10, oy + 8), (ox + 18, oy + 18)):
        base.rect(x, y, 5, 5, "#07051a")
    for k, layer in enumerate(s.frames(2, 1.0)):
        layer.rect(ox + 38, oy + 8 + k, 5, 5, "#7fd3f7")
        layer.rect(ox + 40, oy + 18 - k, 5, 5, "#1d7a5c")
    base.line(ox + 2, oy + 30, ox + 10, oy + 22, "#c98a1a")
    base.rect(ox + 10, oy + 21, 2, 2, PINK)


CARDS = [
    ("ai-agent-workflows", "AI-AGENT-WORKFLOWS", "METHODOLOGY", "AI AGENTS AS MY CODE LAYER", PINK, ill_terminal, False),
    ("design-coloseum", "DESIGN COLOSSEUM", "AI · EXPERIMENT", "6 DESIGN SKILLS, SCORED BLIND", YELLOW, ill_colosseum, False),
    ("pricepoint-pricing-sandbox", "PRICEPOINT", "AI · SAAS", "HOTEL PRICING WITH CLAUDE", CYAN, ill_hotel, False),
    ("vcc-march-06", "VCC-MARCH-06", "3D · WEBGL", "BUILD YOUR OWN FESTIVAL", VIOLET, ill_stage, True),
    ("superfan1", "SUPERFAN1", "SEO · GEO", "WORLD CUP 2026 GUIDE", LIME, ill_goal, False),
    ("esli", "ESLI", "GAME · 110 KB", "A PIXEL QUEST: DO IT SCARED", ORANGE, ill_esli, True),
]


def card(slug, name, cat, tagline, accent, ill, live):
    W, H = 128, 80
    s = Scene(W, H, 3)
    base = s.layer()
    panel(base, 0, 0, W, H, PANEL, accent)
    panel(base, 2, 2, W - 4, H - 4, PANEL, None)
    for x in range(3, W - 3):
        base.dot(x, 3, "#1a1238")
    badge = "LIVE" if live else "REPO"
    bw = text_w(badge, SMALL) + 10
    panel(base, W - bw - 5, 5, bw, 9, "#0f2a1f" if live else PANEL2, GREEN if live else "#4a3a9a")
    base.text(badge, W - bw + 2, 7, GREEN if live else MUTED, SMALL)
    dot = s.blink(1.2, 0.2) if live else base
    dot.rect(W - bw - 2, 8, 2, 3, GREEN if live else MUTED)
    ill(s, base, (W - 48) // 2, 7)
    base.rect(20, 40, W - 40, 1, LINE)
    text = s.layer()
    centered(text, cat, 46, accent, W, SMALL, gap=2)
    centered(text, name, 54, WHITE, W)
    centered(text, tagline, 66, MUTED, W, SMALL)
    s.save(f"card-{slug}", f"{name.lower()}: {tagline.lower()}", radius=0)


# ---------------------------------------------------------------- icons, bars, buttons

ICONS = {
    "about": (["...kkkk...", ".kkddddkk.", ".kdkkkkdk.", "kdkkmmkkdk", "kdkmyymkdk", "kdkmyymkdk", "kdkkmmkkdk", ".kdkkkkdk.", ".kkddddkk.", "...kkkk..."],
              {"k": "#2b2160", "d": "#5a4ab0", "m": PINK, "y": "#0b0820"}),
    "impact": (["........c.", ".......ccc", "......c.c.", ".....c..c.", "..y.c...c.", ".y.c....c.", "y..p..ccc.", "...p..c.c.", "..pp.cc.c.", "kkkkkkkkkk"],
               {"c": CYAN, "y": YELLOW, "p": PINK, "k": "#6b5fb0"}),
    "headliners": (["....yy....", "....yy....", "...yyyy...", "yyyyyyyyyy", ".yyyyyyyy.", "..yyyyyy..", "..yyoyyy..", ".yyo..yyy.", ".yo....yy.", "yo......oy"],
                   {"y": YELLOW, "o": ORANGE}),
    "shipped": (["....pp....", ".p.pppp.p.", "..pppppp..", ".pppkkppp.", "pppk..kppp", "pppk..kppp", ".pppkkppp.", "..pppppp..", ".p.pppp.p.", "....pp...."],
                {"p": PINK, "k": "#8a1f5a"}),
    "backstage": (["..k....k..", "...k..k...", "....kk....", "..cccccc..", "..cwwwwc..", "..cwppwc..", "..cwwwwc..", "..ckkkkc..", "..cwwwwc..", "..cccccc.."],
                  {"k": PINK, "c": CYAN, "w": WHITE, "p": "#2b2160"}),
    "rig": (["vvvvvvvvvv", "vkkkkkkkkv", "vkkddddkkv", "vkdyyyydkv", "vkdyccydkv", "vkdyyyydkv", "vkkddddkkv", "vkkkyykkkv", "vkkkkkkkkv", "vvvvvvvvvv"],
            {"v": VIOLET, "k": "#1a1433", "d": "#4a3a9a", "y": YELLOW, "c": INK}),
    "education": (["..........", "....kk....", "..kkkkkk..", "kkkkkkkkkk", "..kkkkkkky", "..mkkkkm.y", "..mmmmmm.y", "........yy", "..........", ".........."],
                  {"k": "#6b5fb0", "m": "#4a3a9a", "y": YELLOW}),
    "connect": (["..........", "oooooooooo", "ooooo.oooo", ".oooooooo.", "..oo.ooo..", ".oooooooo.", "ooooo.oooo", "oooooooooo", "..........", ".........."],
                {"o": ORANGE}),
}


def icon(name):
    rows, pal = ICONS[name]
    s = Scene(10, 10, 3)
    s.layer().sprite(rows, 0, 0, pal)
    s.save(f"h-{name}", "", radius=0)


BARS = [
    ("story", "about", "HOW I GOT HERE", "FROM ECOMMERCE MANAGER TO TECH INNOVATION LEAD", PINK),
    ("career", "impact", "FULL CAREER LOG", "ROLES, DATES AND THE NUMBERS BEHIND THEM", CYAN),
    ("backstage", "backstage", "BACKSTAGE", "CLIENTS, SIDE PROJECTS AND MORE LIVE DEMOS", YELLOW),
    ("education", "education", "EDUCATION", "MBA, ENGINEERING AND FOUR LANGUAGES", LIME),
]


def bar(slug, ico, title, subtitle, accent):
    W, H = 300, 34
    s = Scene(W, H, 4)
    base = s.layer()
    panel(base, 0, 0, W, H, PANEL, accent)
    panel(base, 6, 7, 22, 20, PANEL2, "#3b3170")
    rows, pal = ICONS[ico]
    base.sprite(rows, 7, 7, pal, 2)
    base.text(title, 36, 7, WHITE, scale=2)
    base.text(subtitle, 36, 24, MUTED, SMALL)
    hint = "OPEN"
    hx = W - text_w(hint) - 18
    base.text(hint, hx, 14, YELLOW)
    s.blink(1.0, 0.2).text("▼", W - 14, 14, YELLOW)
    s.save(f"bar-{slug}", f"{title.title()}: {subtitle.lower()}. Click to open.", radius=0)


BUTTONS = [
    ("website", "ACIDMKT.COM", PINK, "#b02a78", ["..kkk..", ".k.k.k.", "kkkkkkk", "k..k..k", "kkkkkkk", ".k.k.k.", "..kkk.."]),
    ("linkedin", "LINKEDIN", CYAN, "#1a9da0", ["kkkkkkk", "k.kkkkk", "kkkkkkk", "k.k..kk", "k.k.k.k", "k.k.k.k", "kkkkkkk"]),
    ("portfolio", "PORTFOLIO", YELLOW, "#c98a1a", ["kkkkkkk", "k.....k", "k.k...k", "k...k.k", "k..kkkk", "k.kkkkk", "kkkkkkk"]),
]


def button(slug, label, face, shade, glyph_rows):
    tw = text_w(label)
    W, H = tw + 22, 15
    s = Scene(W, H, 4)
    base = s.layer()
    panel(base, 0, 0, W, H, shade, INK)
    panel(base, 0, 0, W, H - 2, face, INK)
    base.sprite(glyph_rows, 5, 3, {"k": INK})
    base.text(label, 15, 3, INK)
    s.save(f"btn-{slug}", label.lower(), radius=0)


def main():
    OUT.mkdir(exist_ok=True)
    hero()
    last_call()
    stats()
    stack()
    for c in CARDS:
        card(*c)
    for name in ICONS:
        icon(name)
    for b in BARS:
        bar(*b)
    for b in BUTTONS:
        button(*b)
    for f in sorted(OUT.glob("*.svg")):
        print(f"{f.stat().st_size:>8}  {f.name}")


if __name__ == "__main__":
    main()
