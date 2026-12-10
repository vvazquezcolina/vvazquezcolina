#!/usr/bin/env python3
"""Pixel-art SVGs for the profile README. Regenerate with: python3 scripts/build.py"""

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

INK = "#1a1410"
PANEL = "#1c2420"
PANEL2 = "#26302c"
LINE = "#3d4b55"
MUTED = "#b9c4bd"
WHITE = "#f4f1e8"
PINK = "#ff8fb1"
CYAN = "#6fe0ec"
YELLOW = "#ffd166"
ORANGE = "#ff9f5a"
LIME = "#b5e86b"
VIOLET = "#c3a6ff"
GREEN = "#8ef0b5"

# beach café
SKY = [(0, "#5cc6f2"), (16, "#71cff5"), (32, "#88d8f7"), (48, "#a0e1f9"), (62, "#b8eafb"), (73, "#cdf1fc")]
SAND, SAND2, SAND_SH = "#f2d9a6", "#ead08f", "#d9b273"
WOOD_D, WOOD, WOOD_L = "#4e3018", "#7a4f29", "#a06a38"
THATCH = ["#e3b25c", "#cf9a45", "#b98535", "#f0c978"]
CREAM, BROWN, ESPRESSO = "#fff3d6", "#5b3a1e", "#2f1c10"
CHROME, CHROME_D = "#c9d3dc", "#7d8f99"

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
< ..# .#. #.. .#. ..#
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

    def disc(self, cx, cy, r, c):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + r:
                    self.dot(x, y, c)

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

    def drift(self, dx, dur):
        """Layer that slides dx px and back, one pixel at a time."""
        self.n += 1
        p = f"a{self.n}"
        self.css.append(
            f"@keyframes {p}{{to{{transform:translateX({dx}px)}}}}.{p}{{animation:{p} {dur}s steps({abs(dx)}) infinite alternate}}"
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
    return {"k": INK, "b": body, "d": dark, "w": "#1d2630", "e": "#7ff9ff", "a": "#9fb0bd", "y": YELLOW}


# ---------------------------------------------------------------- scenery

DAY_PALM = {"trunk_hi": "#c99c6a", "trunk_a": "#a57a4c", "trunk_b": "#8a6238",
            "hi": "#56c46e", "mid": "#2e9150", "dark": "#1c6b3c", "nut": "#6b4423"}


def silhouette(color):
    return dict.fromkeys(DAY_PALM, color)


def palm(s, base, ctrl, crown, delay, colors=DAY_PALM):
    trunk = s.layer()
    for i in range(81):
        t = i / 80
        x = (1 - t) ** 2 * base[0] + 2 * (1 - t) * t * ctrl[0] + t * t * crown[0]
        y = (1 - t) ** 2 * base[1] + 2 * (1 - t) * t * ctrl[1] + t * t * crown[1]
        xi, yi = round(x), round(y)
        w = 4 if t < 0.35 else 3
        for dx in range(w):
            c = colors["trunk_hi"] if dx == 0 else colors["trunk_a" if (yi // 3) % 2 else "trunk_b"]
            trunk.dot(xi - w // 2 + dx, yi, c)
    for cx, cy in ((-2, 1), (1, 2), (-1, 3)):
        trunk.rect(crown[0] + cx, crown[1] + cy, 2, 2, colors["nut"])
    fronds = [(-24, -5, 15), (-17, -12, 11), (-6, -14, 7), (6, -14, 7), (17, -12, 11), (24, -5, 15), (-13, 1, 10), (13, 1, 10)]
    for k, layer in enumerate(s.frames(2, 1.6, delay)):
        for dx, dy, droop in fronds:
            n = max(abs(dx), abs(dy)) * 2
            for i in range(n + 1):
                t = i / n
                x = round(crown[0] + dx * t)
                y = round(crown[1] + dy * t + (droop + 1.6 * k) * t * t)
                layer.dot(x, y, colors["hi"])
                layer.dot(x, y + 1, colors["mid"])
                if t < 0.65:
                    layer.dot(x, y + 2, colors["dark"])
                if i % 2 == 0 and 0.15 < t < 0.97:
                    for k2 in range(2 if t < 0.75 else 1):
                        layer.dot(x, y + 2 + k2 + (1 if t < 0.65 else 0), colors["mid"])


def cloud(layer, x, y, w):
    layer.rect(x, y + 3, w, 4, "#ffffff")
    for fx, dy, fr in ((0.25, 1, 6), (0.55, -1, 5), (0.82, 2, 7)):
        layer.disc(x + round(w * fx), y + 3 + dy, max(2, w // fr), "#ffffff")
    layer.rect(x + 1, y + 7, w - 2, 1, "#d3ecf7")


def bot(layer, rows, x, y, body, dark):
    layer.sprite(rows, x, y, bot_palette(body, dark))


def cup(layer, x, y, body=CREAM, coffee="#6b4423"):
    layer.rect(x, y, 5, 4, body)
    layer.rect(x, y, 5, 1, coffee)
    layer.dot(x + 5, y + 1, body)
    layer.dot(x + 5, y + 2, body)
    layer.rect(x - 1, y + 4, 7, 1, CHROME_D)


def steam(s, spots, dur=1.5):
    """Wisps that rise over cups; spots = [(x, y_top)]."""
    for k, layer in enumerate(s.frames(3, dur, alpha=0.85)):
        for x, y in spots:
            for j in range(4):
                layer.dot(x + ((j + k) % 3) - 1, y - j * 2 - k, "#ffffff")


def sign_title(layer, s_text, y, w, scale=3):
    """Cream lettering with a brown outline and drop shadow, readable over sky."""
    tx = (w - text_w(s_text, scale=scale)) // 2
    layer.text(s_text, tx, y + 3, ESPRESSO, scale=scale)
    for dx, dy in ((-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1), (-1, 2), (0, 2), (1, 2)):
        layer.text(s_text, tx + dx, y + dy, BROWN, scale=scale)
    layer.text(s_text, tx, y, lambda j: "#fffaf0" if j < 4 else "#ffe2a8", scale=scale)
    return tx


# ---------------------------------------------------------------- hero


def hero():
    W, H, HZ, SH = 300, 135, 82, 99
    s = Scene(W, H, 4)
    rnd = random.Random(12)

    gradient(s.layer(), SKY, W, HZ)
    sun = s.layer()
    sun.disc(5, 5, 11, "#ffe27a")
    sun.disc(5, 5, 8, "#fff6c2")
    for k, layer in enumerate(s.frames(2, 1.8)):
        for ang in (15, 45, 75):
            a = math.radians(ang)
            for r in range(14, 18 + 3 * k):
                layer.dot(5 + round(r * math.cos(a)), 5 + round(r * math.sin(a)), "#ffe27a")

    for x, y, w, dx, dur in ((6, 46, 30, 14, 50), (236, 40, 34, -12, 60), (74, 70, 20, 10, 40)):
        cloud(s.drift(dx, dur), x, y, w)

    for k, layer in enumerate(s.frames(2, 0.8)):
        for gx, gy in ((257, 51), (270, 55)):
            wing = -1 if k == 0 else 1
            for dx in (-3, -2, -1, 1, 2, 3):
                layer.dot(gx + dx, gy + (wing if abs(dx) == 3 else 0), "#3a4a55")
            layer.dot(gx, gy + 1, "#3a4a55")

    sea = s.layer()
    for y in range(HZ, SH):
        c = "#1f9ec4" if y < HZ + 6 else ("#2bb8d4" if y < SH - 5 else "#5ad2dc")
        sea.rect(0, y, W, 1, c)
    sea.rect(0, HZ, W, 1, "#178bb0")
    for _ in range(40):
        sea.rect(rnd.randrange(W), rnd.randrange(HZ + 2, SH - 3), rnd.randrange(3, 9), 1, rnd.choice(["#4cc6dc", "#178fb5"]))
    boat = s.drift(-40, 90)
    boat.rect(232, HZ - 2, 12, 2, "#ffffff")
    boat.rect(234, HZ, 8, 1, "#c9d3dc")
    for j in range(9):
        boat.rect(238 - j // 2, HZ - 3 - j, 1 + j // 2, 1, "#ffffff")
    boat.rect(238, HZ - 12, 1, 10, WOOD)
    boat.rect(234, HZ - 6, 4, 1, PINK)
    for layer in s.frames(3, 1.4):
        for _ in range(18):
            layer.rect(rnd.randrange(W), rnd.randrange(HZ + 1, SH - 2), rnd.randrange(1, 3), 1, "#e9fdff")

    sand = s.layer()
    for y in range(SH, H):
        for x in range(W):
            sand.dot(x, y, SAND2 if (x * 7 + y * 3) % 11 == 0 else SAND)
    for _ in range(90):
        sand.dot(rnd.randrange(W), rnd.randrange(SH + 2, H), rnd.choice(["#e0bd7c", "#fbe9c4"]))
    for k, layer in enumerate(s.frames(2, 1.8)):
        for x in range(W):
            y = SH - 1 if ((x + 3 * k) // 5) % 2 else SH
            layer.dot(x, y, "#ffffff" if (x + k) % 3 else "#bdeff5")
            layer.dot(x, y + 1, "#dcc08a")
    shade = s.layer()
    for x, y, w in ((36, 124, 54), (100, 124, 100), (220, 124, 30)):
        shade.rect(x, y, w, 2, SAND_SH)

    palm(s, (14, 136), (6, 104), (22, 70), 0)
    palm(s, (284, 136), (294, 104), (276, 72), 0.8)

    # table under an umbrella: two bots on laptops
    umb = s.layer()
    umb.rect(61, 80, 2, 32, WOOD_L)
    for y in range(78, 87):
        hw = 4 + (y - 78) * 3
        for x in range(62 - hw, 62 + hw + 1):
            if y == 86 and x % 2:
                continue
            umb.dot(x, y, "#ff7a59" if ((x - 62) // 5) % 2 else CREAM)
    umb.rect(61, 76, 2, 2, WOOD)
    for x, body, dark, delay in ((40, CYAN, "#2a9fae", 0.0), (66, PINK, "#c95a80", 0.25)):
        a, b = s.frames(2, 0.5, delay)
        bot(a, BOT_DOWN[:12], x, 94, body, dark)
        bot(b, BOT_DOWN[:12], x, 95, body, dark)
    table = s.layer()
    for lx in (42, 68):
        panel(table, lx, 105, 11, 7, CHROME, CHROME_D)
        table.rect(lx + 5, 107, 2, 2, PINK)
    table.rect(36, 112, 54, 2, WOOD_L)
    table.rect(36, 114, 54, 1, WOOD)
    table.rect(42, 115, 2, 9, WOOD)
    table.rect(82, 115, 2, 9, WOOD)
    bubble = s.blink(2.2, 0.0)
    panel(bubble, 22, 90, 17, 9, "#ffffff", CHROME_D)
    bubble.text("</>", 25, 92, ESPRESSO, SMALL)
    bubble.dot(39, 96, CHROME_D)

    # the palapa café
    roof = s.layer()
    for y in range(68, 86):
        t = (y - 68) / 17
        x0, x1 = round(138 - t * 52), round(162 + t * 52)
        for x in range(x0, x1 + 1):
            c = THATCH[(x * 7919) % 3]
            if (y - 68) % 5 == 4:
                c = THATCH[2]
            elif (x + y * 2) % 9 == 0:
                c = THATCH[3]
            roof.dot(x, y, c)
    for x in range(86, 215):
        if x % 2 == 0:
            roof.dot(x, 86, THATCH[2])
        if x % 4 == 0:
            roof.dot(x, 87, THATCH[2])
    roof.rect(136, 66, 28, 2, WOOD)
    roof.rect(147, 63, 6, 3, THATCH[2])
    posts = s.layer()
    for px in (96, 201):
        posts.rect(px, 86, 3, 38, WOOD)
        posts.rect(px, 86, 1, 38, WOOD_L)

    a, b = s.frames(2, 1.0)
    bot(a, BOT_DOWN[:12], 116, 90, ORANGE, "#c96a2a")
    bot(b, BOT_UP[:12], 116, 90, ORANGE, "#c96a2a")

    machine = s.layer()
    panel(machine, 150, 89, 22, 15, CHROME, CHROME_D)
    machine.rect(151, 89, 20, 2, "#8a99a6")
    machine.rect(155, 93, 12, 2, "#e4572e")
    machine.rect(152, 92, 2, 2, "#ffffff")
    machine.rect(158, 96, 6, 2, "#5a6b75")
    machine.rect(164, 97, 5, 1, ESPRESSO)
    machine.rect(154, 102, 14, 1, "#5a6b75")
    cup(machine, 158, 99)
    for x in (152, 157, 162):
        machine.rect(x, 86, 4, 3, CREAM)

    counter = s.layer()
    counter.rect(102, 103, 96, 1, "#c58a4e")
    counter.rect(102, 104, 96, 2, WOOD_L)
    counter.rect(104, 106, 92, 17, WOOD)
    for x in range(110, 196, 8):
        counter.rect(x, 106, 1, 17, WOOD_D)
    counter.rect(102, 123, 96, 1, WOOD_D)
    centered(counter, "CAFÉ · AI · CODE", 111, CREAM, 300, SMALL)
    cup(counter, 178, 99)
    cup(counter, 188, 99)
    steam(s, [(160, 97), (180, 97), (190, 97)])
    stools = s.layer()
    for x in (118, 172):
        stools.rect(x, 116, 9, 2, "#e4572e")
        stools.rect(x + 4, 118, 2, 6, "#5a6b75")

    board = s.layer()
    panel(board, 222, 95, 28, 24, WOOD, WOOD_D)
    board.rect(224, 97, 24, 20, PANEL)
    board.rect(224, 119, 2, 6, WOOD)
    board.rect(246, 119, 2, 6, WOOD)
    for i, (line, c) in enumerate((("MENU", CREAM), ("AGENTS", PINK), ("MCP", CYAN))):
        board.text(line, 236 - text_w(line, SMALL) // 2, 99 + i * 6, c, SMALL)

    text = s.layer()
    sign_title(text, "VICTOR VÁZQUEZ", 12, W)
    sub = "OPEN DAILY IN CANCÚN · AI ENGINEER & TECH PM"
    sx = centered(text, sub, 40, ESPRESSO, W + 6)
    s.blink(1.4, 0.25).rect(sx - 6, 42, 3, 3, "#2fbf71")

    label = "TODAY'S BREW"
    key_w = text_w("ORDER") + 18
    box_w = key_w + text_w(label, scale=2) + 16
    bx, by = (W - box_w) // 2, 50
    panel(text, bx, by, box_w, 19, WOOD, WOOD_D)
    text.rect(bx + 2, by + 1, box_w - 4, 1, WOOD_L)
    panel(text, bx + 3, by + 3, key_w, 13, CREAM, "#d9b98a")
    cup(text, bx + 7, by + 7, ESPRESSO, ESPRESSO)
    s.blink(1.0, 0.0).sprite(["#.#", ".#.", "#.#"], bx + 8, by + 3, {"#": "#b9a88f"})
    text.text("ORDER", bx + 16, by + 6, ESPRESSO)
    text.text(label, bx + key_w + 9, by + 3, CREAM, scale=2)

    s.save("hero", "Victor Vázquez, AI engineer and tech PM, open daily in Cancún: a beach café where AI agents brew espresso and code on laptops by the Caribbean. Click to see today's brew.", radius=4)


# ---------------------------------------------------------------- footer


def closing_time():
    W, H, HZ = 300, 84, 58
    s = Scene(W, H, 4)
    rnd = random.Random(5)
    gradient(s.layer(), [(0, "#4f5fc4"), (10, "#6f6ad0"), (20, "#9a72c8"), (29, "#d27fa8"),
                         (37, "#f08f8a"), (44, "#ffa66e"), (51, "#ffc56a")], W, HZ)
    sun = s.layer()
    for y in range(HZ - 14, HZ):
        for x in range(136, 165):
            if (x - 150) ** 2 + (y - HZ) ** 2 <= 14 * 14:
                sun.dot(x, y, "#fff0a8" if (x - 150) ** 2 + (y - HZ) ** 2 <= 100 else "#ffd36a")
    sea = s.layer()
    for y in range(HZ, 68):
        sea.rect(0, y, W, 1, "#3a5fa8" if y > HZ else "#ffd36a")
    for layer in s.frames(3, 1.6):
        for y in range(HZ + 2, 68, 2):
            hw = 5 + (y - HZ)
            for _ in range(3):
                layer.rect(rnd.randrange(150 - hw, 150 + hw), y, rnd.randrange(2, 6), 1, rnd.choice(["#ffd36a", "#ffb36a"]))
    sand = s.layer()
    for y in range(68, H):
        for x in range(W):
            sand.dot(x, y, "#c8955c" if (x * 7 + y * 3) % 11 == 0 else "#d9a96e")
    palm(s, (22, 88), (12, 66), (30, 44), 0, silhouette("#3a2a4a"))
    palm(s, (278, 88), (290, 66), (270, 46), 0.8, silhouette("#3a2a4a"))
    a, b = s.frames(2, 0.9)
    bot(a, BOT_UP[:12], 143, 53, ORANGE, "#c96a2a")
    bot(b, BOT_DOWN[:12], 143, 54, ORANGE, "#c96a2a")
    stand = s.layer()
    stand.rect(116, 65, 68, 2, WOOD_L)
    stand.rect(118, 67, 64, 13, WOOD)
    for x in range(124, 182, 8):
        stand.rect(x, 67, 1, 13, WOOD_D)
    for x in (122, 170):
        stand.rect(x, 63, 9, 2, "#e4572e")
        stand.rect(x + 1, 57, 1, 6, "#5a6b75")
        stand.rect(x + 7, 57, 1, 6, "#5a6b75")
    panel(stand, 136, 70, 28, 9, CREAM, BROWN)
    stand.text("CLOSED", 139, 72, ESPRESSO, SMALL)
    text = s.layer()
    sign_title(text, "CLOSING TIME", 6, W)
    centered(text, "THANKS FOR STOPPING BY · SEE YOU AT THE NEXT DEPLOY", 31, CREAM, W, SMALL)
    s.save("closing-time", "Closing time: sunset over the Caribbean, the barista bot waves goodbye behind a closed café. Thanks for stopping by, see you at the next deploy.", radius=4)


# ---------------------------------------------------------------- the receipt


RECEIPT = [
    ("ONLINE SALES, YEAR OVER YEAR", "MANDALA GROUP", "+92%", "#d6336c"),
    ("REPOSITORIES, ONE ENGINEER", "MANDALA GROUP", "40+", "#1595b8"),
    ("SEO VISIBILITY PER MONTH", "AMSTAR DMC", "+35%", "#d98a1a"),
    ("RESERVATIONS VIA CRM AUTOMATION", "MESHICO · DUBAI", "+15%", "#2f9e57"),
]


def receipt():
    W, H, x0, x1 = 400, 162, 40, 360
    s = Scene(W, H, 3)
    shadow, paper, ink = s.layer(alpha=0.18), s.layer(), s.layer()

    def edge(x):
        return abs(((x - x0) % 6) - 3)

    for x in range(x0, x1):
        top, bottom = 1 + edge(x), H - 3 - edge(x)
        shadow.rect(x + 2, top + 2, 1, bottom - top, "#000000")
        paper.rect(x, top, 1, bottom - top, "#fffaf0")
    dim, faint = "#8a7a66", "#cbbca3"
    centered(ink, "CAFÉ VÁZQUEZ", 12, ESPRESSO, W, scale=2)
    centered(ink, "CANCUN, MX · ORDER NO. 2026 · SERVED BY AI AGENTS", 30, dim, W, SMALL)

    def dashes(y):
        for x in range(x0 + 8, x1 - 8, 4):
            ink.rect(x, y, 2, 1, faint)

    dashes(39)
    y = 45
    for item, org, value, c in RECEIPT:
        ink.text(item, x0 + 10, y, ESPRESSO)
        ink.text(org, x0 + 10, y + 9, dim, SMALL)
        vw = text_w(value, scale=2)
        vx = x1 - 10 - vw
        ink.text(value, vx, y - 1, c, scale=2)
        for x in range(x0 + 14 + text_w(item), vx - 4, 3):
            ink.dot(x, y + 6, faint)
        y += 20
    dashes(y)
    ink.text("TOTAL", x0 + 10, y + 6, ESPRESSO)
    total = "8+ YEARS IN PRODUCTION"
    ink.text(total, x1 - 10 - text_w(total), y + 6, ESPRESSO)
    stamp = s.layer(alpha=0.85)
    sw = text_w("SHIPPED") + 10
    sx = (W - sw) // 2 - 20
    panel(stamp, sx, y + 3, sw, 13, "#fffaf0", "#d6336c")
    stamp.rect(sx + 2, y + 5, sw - 4, 9, "#fffaf0")
    stamp.text("SHIPPED", sx + 5, y + 6, "#d6336c")
    centered(ink, "THANK YOU · TIPS ARE PAID IN GITHUB STARS", y + 21, dim, W, SMALL)
    s.save("receipt", "The receipt: +92% online sales year over year at Mandala Group, 40+ repositories as one engineer, +35% monthly SEO visibility at Amstar DMC, +15% reservations via CRM automation in Dubai. Total: 8+ years in production.", radius=0)


# ---------------------------------------------------------------- the beans (stack)


STACK = [
    ("AI & AGENTS", PINK, ["CLAUDE CODE", "CLAUDE API", "MCP", "CODEX", "CURSOR", "COPILOT", "OPENAI", "GROK", "V0", "ELEVENLABS"]),
    ("BUILD", CYAN, ["TYPESCRIPT", "NEXT.JS", "REACT", "TAILWIND", "SHADCN/UI", "NODE.JS", "EXPRESS", "NESTJS", "GO", "REMOTION"]),
    ("DATA & INFRA", YELLOW, ["POSTGRESQL", "SUPABASE", "SQLITE", "VERCEL", "HETZNER", "DOCKER", "PM2", "GITHUB ACTIONS", "GITHUB PROJECTS"]),
    ("GROWTH", LIME, ["SEO", "CRO", "GA4", "SEARCH CONSOLE", "META ADS", "GOOGLE ADS", "POWER BI", "SHEETS API", "WHATSAPP (BAILEYS)"]),
]


def stack():
    W, M = 400, 12
    rows, y = [], M + 4
    for label, c, items in STACK:
        rows.append(("label", M, y, label, c))
        y += 12
        x = M
        for item in items:
            w = text_w(item) + 8
            if x + w > W - M:
                x, y = M, y + 15
            rows.append(("chip", x, y, item, c))
            x += w + 4
        y += 21
    H = y - 6 + 6
    s = Scene(W, H, 3)
    frame, text = s.layer(), s.layer()
    panel(frame, 0, 0, W, H, WOOD, WOOD_D)
    frame.rect(2, 1, W - 4, 1, WOOD_L)
    frame.rect(5, 5, W - 10, H - 10, PANEL)
    for x, y0 in ((2, 2), (W - 4, 2), (2, H - 4), (W - 4, H - 4)):
        frame.rect(x, y0, 2, 2, WOOD_D)
    dots = s.blink(2.0, 0.3)
    for kind, x, y0, label, c in rows:
        if kind == "label":
            dots.rect(x, y0 + 2, 3, 3, c)
            text.text(label, x + 6, y0, c)
        else:
            w = text_w(label) + 8
            panel(frame, x, y0, w, 13, PANEL2, "#4a5a52")
            text.text(label, x + 4, y0 + 3, WHITE)
    s.save("stack", "The beans. AI and agents: " + ", ".join(STACK[0][2]) + ". Build: " + ", ".join(STACK[1][2])
           + ". Data and infra: " + ", ".join(STACK[2][2]) + ". Growth: " + ", ".join(STACK[3][2]) + ".", radius=0)


# ---------------------------------------------------------------- the menu (project cards)


def ill_terminal(s, base, ox, oy):
    panel(base, ox + 2, oy + 4, 34, 24, "#0f1412", "#5a6b75")
    base.rect(ox + 3, oy + 5, 32, 3, LINE)
    for i, c in enumerate(("#ff5f6d", YELLOW, GREEN)):
        base.dot(ox + 5 + i * 3, oy + 6, c)
    base.text(">", ox + 5, oy + 10, PINK, SMALL)
    for j, n in enumerate((14, 9, 18)):
        base.rect(ox + 10, oy + 11 + j * 4, n, 1, [GREEN, CYAN, VIOLET][j])
    s.blink(1.0).rect(ox + 5, oy + 22, 3, 4, WHITE)
    base.sprite(BOT_UP[:9], ox + 33, oy + 14, bot_palette(CYAN, "#2a9fae"))


def ill_colosseum(s, base, ox, oy):
    stone, shade, hole = "#e9c99b", "#c9a46b", "#3b2a20"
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
    s.blink(1.6, 0.3).sprite(["..y..", ".yyy.", "yyyyy", ".yyy.", "y...y"], ox + 21, oy + 1, {"y": YELLOW})


def ill_hotel(s, base, ox, oy):
    base.rect(ox + 6, oy + 6, 18, 24, "#4a5a64")
    base.rect(ox + 6, oy + 6, 18, 1, "#7d8f99")
    win = s.blink(2.2, 0.2)
    rnd = random.Random(3)
    for y in range(oy + 9, oy + 28, 3):
        for x in range(ox + 8, ox + 22, 3):
            (win if rnd.random() < 0.2 else base).rect(x, y, 2, 2, YELLOW if rnd.random() < 0.65 else "#7d8f99")
    base.text("H", ox + 13, oy + 1, PINK, SMALL)
    pts = [(28, 26), (32, 22), (35, 24), (39, 16), (42, 18), (46, 9)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        base.line(ox + x0, oy + y0, ox + x1, oy + y1, CYAN)
    base.sprite(["..c..", ".ccc.", "c.c.c"], ox + 44, oy + 5, {"c": CYAN})
    panel(base, ox + 26, oy + 4, 11, 9, YELLOW, "#c98a1a")
    base.text("$", ox + 29, oy + 5, INK)


def ill_stage(s, base, ox, oy):
    for layer, frame in zip(s.frames(2, 0.8, alpha=0.6), (((14, 30), (34, 30)), ((8, 30), (40, 30)))):
        for (sx, ex), c in zip(((ox + 16, ox + frame[0][0]), (ox + 32, ox + frame[1][0])), (PINK, CYAN)):
            layer.line(sx, oy + 6, ex, oy + 26, c)
    base.rect(ox + 6, oy + 4, 36, 2, "#9fb0bd")
    for x in range(ox + 6, ox + 42, 3):
        base.dot(x, oy + 6, "#7d8f99")
    base.rect(ox + 6, oy + 4, 2, 22, "#9fb0bd")
    base.rect(ox + 40, oy + 4, 2, 22, "#9fb0bd")
    for x in (ox + 1, ox + 43):
        base.rect(x, oy + 14, 5, 12, "#141a17")
        base.rect(x + 1, oy + 16, 3, 3, "#5a6b75")
        base.rect(x + 1, oy + 21, 3, 3, "#5a6b75")
    base.rect(ox + 4, oy + 26, 40, 3, "#4a5a64")
    for x in range(ox + 4, ox + 44, 4):
        base.rect(x, oy + 29, 3, 2, "#0f1412")
        base.rect(x + 1, oy + 28, 1, 1, "#0f1412")


def ill_goal(s, base, ox, oy):
    base.rect(ox + 4, oy + 6, 34, 2, WHITE)
    base.rect(ox + 4, oy + 6, 2, 22, WHITE)
    base.rect(ox + 36, oy + 6, 2, 22, WHITE)
    for y in range(oy + 8, oy + 28):
        for x in range(ox + 6, ox + 36):
            if (x + y) % 3 == 0:
                base.dot(x, y, "#5a6b75")
    base.rect(ox, oy + 28, 48, 3, "#2e9150")
    ball = ["..www..", ".wkwkw.", "wwwkwww", "wkwwwkw", "wwwkwww", ".wkwkw.", "..www.."]
    for layer, dy in zip(s.frames(2, 0.6), (21, 17)):
        layer.sprite(ball, ox + 38, oy + dy, {"w": WHITE, "k": INK})


def ill_esli(s, base, ox, oy):
    panel(base, ox + 6, oy + 4, 28, 24, YELLOW, "#c98a1a")
    y = oy + 6
    for c, n in (("#7fd3f7", 6), ("#c7a8ff", 6), ("#ff9ccf", 4)):
        base.rect(ox + 8, y, 24, n, c)
        y += n
    base.rect(ox + 8, oy + 22, 24, 4, "#2e9150")
    base.rect(ox + 24, oy + 8, 4, 4, "#fff1c1")
    for x, y in ((ox + 10, oy + 8), (ox + 18, oy + 18)):
        base.rect(x, y, 5, 5, "#0f1412")
    for k, layer in enumerate(s.frames(2, 1.0)):
        layer.rect(ox + 38, oy + 8 + k, 5, 5, "#7fd3f7")
        layer.rect(ox + 40, oy + 18 - k, 5, 5, "#2e9150")
    base.line(ox + 2, oy + 30, ox + 10, oy + 22, "#c98a1a")
    base.rect(ox + 10, oy + 21, 2, 2, PINK)


def ill_tracking(s, base, ox, oy):
    panel(base, ox + 2, oy + 4, 30, 24, "#0f1412", "#5a6b75")
    base.rect(ox + 3, oy + 5, 28, 3, LINE)
    for i, c in enumerate(("#ff5f6d", YELLOW, GREEN)):
        base.dot(ox + 5 + i * 3, oy + 6, c)
    for i, (h, c) in enumerate(((6, CYAN), (11, PINK), (8, YELLOW), (14, GREEN))):
        base.rect(ox + 6 + i * 6, oy + 26 - h, 4, h, c)
    for k, layer in enumerate(s.frames(3, 1.2)):
        layer.rect(ox + 29 + k * 2, oy + 16 - k * 2, 2, 2, CYAN)
    cx, cy, r = ox + 39, oy + 12, 7
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            d2 = (x - cx) ** 2 + (y - cy) ** 2
            if d2 <= (r - 2) ** 2 + r:
                base.dot(x, y, "#173527")
            elif d2 <= r * r + r:
                base.dot(x, y, WHITE)
    base.line(cx - 3, cy, cx - 1, cy + 2, GREEN)
    base.line(cx - 1, cy + 2, cx + 3, cy - 2, GREEN)
    base.line(cx + 5, cy + 5, cx + 8, cy + 9, WOOD_L, 2)


CARDS = [
    ("claude-tracking", "CLAUDE-TRACKING", "OPEN SOURCE · PLUGIN", "AUDITS GRADED BY THE NETWORK", GREEN, ill_tracking, False),
    ("ai-agent-workflows", "AI-AGENT-WORKFLOWS", "METHODOLOGY", "AI AGENTS AS MY CODE LAYER", PINK, ill_terminal, False),
    ("design-coloseum", "DESIGN COLOSSEUM", "AI · EXPERIMENT", "6 DESIGN SKILLS, SCORED BLIND", YELLOW, ill_colosseum, True),
    ("pricepoint-pricing-sandbox", "PRICEPOINT", "AI · SAAS", "HOTEL PRICING WITH AI", CYAN, ill_hotel, True),
    ("vcc-march-06", "VCC-MARCH-06", "3D · WEBGL", "BUILD YOUR OWN FESTIVAL", VIOLET, ill_stage, True),
    ("esli", "ESLI", "GAME · 110 KB", "A PIXEL QUEST: DO IT SCARED", ORANGE, ill_esli, True),
]


def card(slug, name, cat, tagline, accent, ill, live):
    W, H = 128, 80
    s = Scene(W, H, 3)
    base = s.layer()
    panel(base, 0, 0, W, H, WOOD, WOOD_D)
    base.rect(2, 1, W - 4, 1, WOOD_L)
    base.rect(3, 3, W - 6, H - 6, PANEL)
    badge = "LIVE" if live else "REPO"
    bw = text_w(badge, SMALL) + 10
    panel(base, W - bw - 6, 6, bw, 9, "#173527" if live else PANEL2, GREEN if live else "#5a6b75")
    base.text(badge, W - bw + 1, 8, GREEN if live else MUTED, SMALL)
    (s.blink(1.2, 0.2) if live else base).rect(W - bw - 3, 9, 2, 3, GREEN if live else MUTED)
    ill(s, base, (W - 48) // 2, 7)
    base.rect(20, 40, W - 40, 1, "#3d4b45")
    text = s.layer()
    centered(text, cat, 46, accent, W, SMALL, gap=2)
    centered(text, name, 54, WHITE, W)
    centered(text, tagline, 66, MUTED, W, SMALL)
    s.save(f"card-{slug}", f"{name.lower()}: {tagline.lower()}", radius=0)


# ---------------------------------------------------------------- icons, signs, buttons

ICONS = {
    "about": (["..s..s....", ".s..s.....", "..s..s....", "bbbbbbbb..", "bccccccbbb", "bccccccb.b", "bccccccbbb", ".bccccb...", "..bbbb....", "bbbbbbbbbb"],
              {"s": "#9fb0bd", "b": BROWN, "c": CREAM}),
    "receipt": ([".kkkkkkkk.", ".kwwwwwwk.", ".kwkkkkwk.", ".kwwwwwwk.", ".kwkkkwwk.", ".kwwwwwwk.", ".kwkkkkwk.", ".kwwwwwwk.", ".kwwwwwwk.", ".k.k.k.k.."],
                {"k": BROWN, "w": CREAM}),
    "menu": (["wwwwwwwwww", "wkkkkkkkkw", "wkyyykkkkw", "wkkkkkkkkw", "wkpppkcckw", "wkkkkkkkkw", "wkcccppkkw", "wkkkkkkkkw", "wwwwwwwwww", ".w......w."],
             {"w": WOOD_L, "k": PANEL, "y": YELLOW, "p": PINK, "c": CYAN}),
    "specials": (["....yy....", "....yy....", "...yyyy...", "yyyyyyyyyy", ".yyyyyyyy.", "..yyyyyy..", "..yyoyyy..", ".yyo..yyy.", ".yo....yy.", "yo......oy"],
                 {"y": YELLOW, "o": ORANGE}),
    "offmenu": (["...kkkk...", ".wwkkkkww.", ".wccccccw.", ".wcllllcw.", ".wccccccw.", ".wcllllcw.", ".wccccccw.", ".wclllccw.", ".wccccccw.", ".wwwwwwww."],
                {"w": WOOD, "k": "#9fb0bd", "c": CREAM, "l": BROWN}),
    "beans": (["...bbb....", "..bbbbb...", ".bbbbdbb..", ".bhbdbbb..", ".bhdbbbb..", ".bbdbbbb..", ".bbbdbbb..", "..bbbdb...", "...bbb....", ".........."],
              {"b": "#8a5530", "d": "#3a2214", "h": "#b87a45"}),
    "education": (["..........", "....kk....", "..kkkkkk..", "kkkkkkkkkk", "..kkkkkkky", "..mkkkkm.y", "..mmmmmm.y", "........yy", "..........", ".........."],
                  {"k": "#6b7d88", "m": "#4a5a64", "y": YELLOW}),
    "order": (["....yy....", "....yy....", "...yyyy...", "..yyyyyy..", ".yyyyyyyy.", ".yyyywyyy.", ".yyyyyyyy.", "kkkkkkkkkk", ".kkkkkkkk.", ".........."],
              {"y": YELLOW, "w": "#fff6c2", "k": BROWN}),
}


def icon(name):
    rows, pal = ICONS[name]
    s = Scene(10, 10, 3)
    s.layer().sprite(rows, 0, 0, pal)
    s.save(f"h-{name}", "", radius=0)


BARS = [
    ("story", "about", "HOW I GOT HERE", "FROM ECOMMERCE MANAGER TO TECH INNOVATION LEAD"),
    ("career", "receipt", "FULL CAREER LOG", "ROLES, DATES AND THE NUMBERS BEHIND THEM"),
    ("offmenu", "offmenu", "OFF THE MENU", "CLIENTS, SIDE PROJECTS AND MORE LIVE DEMOS"),
    ("education", "education", "EDUCATION", "MBA, ENGINEERING AND FOUR LANGUAGES"),
]


def bar(slug, ico, title, subtitle):
    W, H = 300, 34
    s = Scene(W, H, 4)
    base = s.layer()
    panel(base, 0, 0, W, H, WOOD, WOOD_D)
    base.rect(2, 1, W - 4, 1, WOOD_L)
    for y in (11, 22):
        base.rect(2, y, W - 4, 1, "#6a4423")
    for x, y in ((3, 3), (W - 5, 3), (3, H - 5), (W - 5, H - 5)):
        base.rect(x, y, 2, 2, ESPRESSO)
    panel(base, 8, 7, 22, 20, CREAM, "#d9b98a")
    rows, pal = ICONS[ico]
    base.sprite(rows, 9, 7, pal, 2)
    base.text(title, 38, 7, CREAM, scale=2)
    base.text(subtitle, 38, 24, "#f3d9a8", SMALL)
    hx = W - text_w("OPEN") - 20
    base.text("OPEN", hx, 14, YELLOW)
    s.blink(1.0, 0.2).text("▼", W - 16, 14, YELLOW)
    s.save(f"bar-{slug}", f"{title.title()}: {subtitle.lower()}. Click to open.", radius=0)


BUTTONS = [
    ("hire", "HIRE ME", YELLOW, "#c98a1a", ["kkkkkkk", "kk...kk", "k.k.k.k", "k..k..k", "k.....k", "kkkkkkk", "......."]),
    ("linkedin", "LINKEDIN", CYAN, "#2a9fae", ["kkkkkkk", "k.kkkkk", "kkkkkkk", "k.k..kk", "k.k.k.k", "k.k.k.k", "kkkkkkk"]),
    ("website", "ACIDMKT.COM", PINK, "#c95a80", ["..kkk..", ".k.k.k.", "kkkkkkk", "k..k..k", "kkkkkkk", ".k.k.k.", "..kkk.."]),
    ("portfolio", "PORTFOLIO", LIME, "#7fae3f", ["kkkkkkk", "k.....k", "k.k...k", "k...k.k", "k..kkkk", "k.kkkkk", "kkkkkkk"]),
]


def button(slug, label, face, shade, glyph_rows):
    W, H = text_w(label) + 22, 15
    s = Scene(W, H, 4)
    base = s.layer()
    panel(base, 0, 0, W, H, shade, INK)
    panel(base, 0, 0, W, H - 2, face, INK)
    base.sprite(glyph_rows, 5, 3, {"k": INK})
    base.text(label, 15, 3, INK)
    s.save(f"btn-{slug}", label.lower(), radius=0)


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    hero()
    closing_time()
    receipt()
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
