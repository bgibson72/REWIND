"""Draws Ray's Rewind (main floor, night) as an SVG background, 1920x1080.

Usage: python3 art/store_main.py out.svg

Three layers give the look: inked flat shapes, a multiply layer for darkness,
and a screen layer for light. Change the light layers to get other times of day.
"""
import math
import random
import sys

W, H = 1920, 1080
FLOOR = 800
INK = "#0a1016"
rnd = random.Random(1989)
out = []


def add(s):
    out.append(s)


def poly(pts, fill, sw=2.5, stroke=INK, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    add(f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def rect(x, y, w, h, fill, sw=2.5, r=0, stroke=INK, extra=""):
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def flat(x, y, w, h, fill, op=1.0, r=0):
    rect(x, y, w, h, fill, 0, r, "none", f'opacity="{op}"')


def line(x1, y1, x2, y2, c=INK, sw=2.0, op=1.0):
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" '
        f'stroke-width="{sw}" opacity="{op}"/>')


def path(d, fill="none", sw=2.5, stroke=INK, extra=""):
    add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def circ(x, y, r, fill, sw=2.5, stroke=INK, extra=""):
    add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" {extra}/>')


def ell(x, y, rx, ry, fill, op=1.0, extra=""):
    add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" opacity="{op}" {extra}/>')


def text(x, y, s, size, fill, font="Liberation Sans", anchor="middle", weight="bold", extra=""):
    add(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}" fill="{fill}" {extra}>{s}</text>')


def box(x, y, w, h, fill, r=0, sw=2.5):
    """Inked box with a lit top edge and a shaded right side."""
    rect(x, y, w, h, fill, sw, r)
    flat(x + w * .72, y + 2, w * .28 - 1.5, h - 3, "#000", .2, r)
    flat(x + 2.5, y + 2, w - 5, 2.2, "#fff", .4)


# ---------------------------------------------------------------- structure
def room():
    add('<rect width="1920" height="1080" fill="url(#wall)"/>')
    for _ in range(26):                                     # plaster scuffs
        x, y = rnd.randint(0, W), rnd.randint(200, 540)
        line(x, y, x + rnd.randint(4, 16), y + rnd.randint(-3, 3), "#5c5a55", 1.3, .5)
    rect(-5, 560, W + 10, FLOOR - 560, "url(#wood)")        # panelling
    x = 0
    while x < W:
        line(x, 572, x, FLOOR - 24, "#1d120c", 2.4)
        line(x + 3, 574, x + 3, FLOOR - 24, "#c98a55", 1, .45)
        for _ in range(3):
            gx, gy = x + rnd.randint(8, 34), rnd.randint(580, 740)
            path(f"M{gx} {gy}q{rnd.randint(-4,4)} 16 0 {rnd.randint(24,50)}", "none", 1, "#3a2216", 'opacity=".6"')
        x += 44
    rect(-5, 553, W + 10, 16, "#8a5a38")
    line(0, 556, W, 556, "#f0b983", 1.6, .8)
    rect(-5, FLOOR - 24, W + 10, 24, "#4a2d1d")
    line(0, FLOOR - 21, W, FLOOR - 21, "#c98a55", 1.4, .6)

    rect(-5, -5, W + 10, 72, "#1d2c38")                     # ceiling
    for x in range(-20, W, 64):
        line(x, 0, x, 64, "#0e161d", 2.5)
        line(x + 3, 0, x + 3, 62, "#36505f", 1, .7)
    rect(-5, 62, W + 10, 26, "#2a3f4d")
    line(0, 65, W, 65, "#6f95a8", 1.6, .8)
    for x in range(110, W, 240):
        circ(x, 76, 3, "#0e161d", 1)
    rect(-5, 88, W + 10, 10, "#141f28")


def carpet():
    add(f'<rect x="0" y="{FLOOR}" width="{W}" height="{H-FLOOR}" fill="#5f3829"/>')
    vx, vy = 960, 520
    f = lambda gx, d: (vx + gx * (d - vy) / (FLOOR - vy), d)
    rows = [800, 822, 849, 882, 923, 974, 1036, 1112]
    cols = ["#96492a", "#30464f", "#a87440", "#54291f"]
    for r in range(len(rows) - 1):
        y1, y2 = rows[r], rows[r + 1]
        ym = (y1 + y2) / 2
        for c in range(-16, 17):
            g = c * 84
            a, b = f(g, y1), f(g + 84, y1)
            d, e = f(g, y2), f(g + 84, y2)
            m = f(g + 42, ym)
            if m[0] < -120 or m[0] > W + 120:
                continue
            k = (r + c) % 4
            poly([f(g + 42, y1 + 2), f(g + 78, ym), f(g + 42, y2 - 2), f(g + 6, ym)], cols[k], 1.4, "#2a1610")
            poly([f(g + 42, ym - (y2 - y1) * .22), f(g + 58, ym), f(g + 42, ym + (y2 - y1) * .22), f(g + 26, ym)],
                 cols[(k + 2) % 4], 1, "#2a1610")
            line(*a, *b, "#2a1610", 1, .5)
    for r in rows[1:]:
        line(0, r, W, r, "#2a1610", 1, .35)


def tubes():
    for x in (330, 850, 1370):
        for dx in (50, 330):
            line(x + dx, 96, x + dx, 118, INK, 3)
        rect(x, 114, 380, 15, "#3d5563", 2.5, 3)
        rect(x + 12, 127, 356, 13, "#f4fcff", 1.5, 6, "#8fc4d8")
        for ex in (x + 2, x + 366):
            rect(ex, 125, 12, 18, "#26343e", 2, 2)


# ---------------------------------------------------------------- street side
def street(x, y, w, h):
    """Night street seen through glass."""
    cid = f"c{x}{y}"
    add(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">')
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#sky)"/>')
    for _ in range(int(w * h / 1100)):
        circ(x + rnd.random() * w, y + rnd.random() * 230, rnd.choice([.7, .9, 1.3]), "#cfe6f5", 0, "none", f'opacity="{rnd.uniform(.4,1):.2f}"')
    street_far()
    add('</g>')


def street_far():
    base = 640
    def tree(cx, top, r):
        rect(cx - 5, top + r, 10, base - top - r, "#0b1a26", 0)
        for _ in range(46):
            a, b = rnd.gauss(0, .5), rnd.random()
            circ(cx + a * r * (0.5 + b), top + b * r * 1.9, rnd.uniform(7, 17), rnd.choice(["#0c2030", "#0e2536", "#0b1c2a"]), 0, "none")
    tree(110, 400, 62); tree(600, 420, 60); tree(330, 452, 44)
    # shops across the road
    add('<g transform="translate(92 0)">')
    rect(160, 508, 130, 140, "#1c2f3e", 2); rect(290, 480, 150, 170, "#23323f", 2); rect(440, 520, 110, 130, "#1a2b39", 2)
    rect(154, 500, 142, 12, "#2c4557", 2); rect(284, 472, 162, 12, "#33495a", 2); rect(434, 512, 122, 12, "#2c4557", 2)
    for wx, wy in ((312, 500), (352, 500), (392, 500)):
        rect(wx, wy, 24, 30, "#f2b25f" if wx == 352 else "#142432", 1.6)
    rect(306, 552, 118, 24, "#7e3a2c", 1.8)
    text(365, 569, "PIXEL PALACE", 13, "#ffd9a0")
    rect(312, 584, 106, 50, "#d98f4a", 2); line(365, 584, 365, 634, INK, 2)
    rect(176, 560, 98, 60, "#2f5061", 2); rect(456, 566, 76, 54, "#2f5061", 2)
    path("M40 470Q330 500 640 462M40 482Q330 514 640 476", "none", 1.4, "#07121b")
    add('</g>')
    # street lamp
    rect(380, 372, 5, 280, "#0a151e", 0); path("M382 374q-4 -18 -34 -16", "none", 5, "#0a151e")
    ell(344, 362, 13, 5, "#ffe2a6")


def front():
    # window
    rect(268, 196, 372, 412, "#2b3d49", 3)
    street(282, 210, 344, 384)
    for x in (282 + 114, 282 + 229):
        rect(x - 4, 210, 9, 384, "#40596a", 2); line(x - 1, 212, x - 1, 592, "#a9cddd", 1.3, .8)
    rect(282, 318, 344, 9, "#40596a", 2); line(284, 321, 624, 321, "#a9cddd", 1.3, .8)
    rect(258, 602, 392, 18, "#6d4a32", 2.5); line(262, 605, 646, 605, "#ffd2a0", 1.6, .9)
    for i, (x1, x2) in enumerate(((330, 292), (470, 420))):
        poly([(x1, 330), (x1 + 34, 330), (x2 + 34, 592), (x2, 592)], "#bfe6f5", 0, "none", 'opacity=".07"')
    # door
    rect(46, 188, 196, FLOOR - 188, "#2b3d49", 3)
    rect(58, 200, 172, FLOOR - 206, "#7a3426", 2.5)
    line(61, 203, 61, 790, "#e58a62", 1.8, .7)
    street(82, 226, 124, 420)
    rect(82, 226, 124, 420, "none", 3)
    poly([(150, 226), (180, 226), (118, 646), (88, 646)], "#bfe6f5", 0, "none", 'opacity=".08"')
    rect(82, 664, 124, 106, "#6a2c20", 2); rect(92, 674, 104, 86, "#752f22", 1.8)
    rect(196, 520, 9, 78, "#c9a050", 2, 4); line(199, 526, 199, 590, "#fff0c0", 1.5)
    rect(100, 360, 88, 46, "#efe2c4", 2.2, 3); text(144, 380, "SORRY, WE'RE", 10, "#a33a24"); text(144, 399, "CLOSED", 17, "#a33a24")
    line(116, 360, 144, 338, INK, 1.6); line(172, 360, 144, 338, INK, 1.6)
    # bell
    path("M210 192q2 -14 12 -14q10 0 12 14z", "#d1a34c", 2); circ(222, 195, 3, "#8a6428", 1.4)
    # neon sign in the window
    rect(422, 232, 180, 66, "#101a22", 2.2, 6)
    text(512, 262, "RAY'S", 25, "none", "Liberation Serif", extra='stroke="#ff7b54" stroke-width="1.8" font-style="italic"')
    text(512, 288, "REWIND", 25, "none", extra='stroke="#7fe3ff" stroke-width="1.8" letter-spacing="3"')
    line(452, 232, 452, 212, INK, 1.8); line(572, 232, 572, 212, INK, 1.8)
    # sill things
    def cactus(x):
        path(f"M{x} 602v-34q0 -12 9 -12t9 12v34z", "#4c7050", 2)
        path(f"M{x+18} 584q11 0 11 -14", "none", 6.5, INK); path(f"M{x+18} 584q11 0 11 -14", "none", 3.5, "#4c7050")
        for i in range(4): line(x + 5, 566 + i * 9, x + 7, 562 + i * 9, "#d8e6c0", 1.2)
    cactus(560); poly([(552, 584), (588, 584), (583, 604), (557, 604)], "#a5502f", 2)
    for i, c in enumerate(("#8f3b2a", "#2f5b6b", "#c38b43")):
        box(292 + i * 3, 591 - i * 11, 74 - i * 5, 11, c, sw=2)
    # gumball machine under window
    gx = 330
    rect(gx - 6, 690, 12, 88, "#7c8b92", 2.2); poly([(gx - 30, 800), (gx + 30, 800), (gx + 18, 778), (gx - 18, 778)], "#3b4a52", 2.4)
    poly([(gx - 32, 692), (gx + 32, 692), (gx + 24, 646), (gx - 24, 646)], "#b23c27", 2.5)
    circ(gx, 666, 9, "#c8ced0", 2); line(gx - 6, 666, gx + 6, 666, INK, 2)
    circ(gx, 612, 40, "#8db4c2", 2.6, extra='fill-opacity=".55"')
    for _ in range(80):
        a, r = rnd.uniform(0, 6.28), 34 * rnd.random() ** .5
        px, py = gx + math.cos(a) * r, 612 + math.sin(a) * r
        if py > 598:
            circ(px, py, 6, rnd.choice(["#d9583a", "#e5b04c", "#4f95a5", "#e9e0c8", "#79a266"]), 1.3)
    path(f"M{gx-26} 594q8 -16 22 -18", "none", 3, "#fff", 'opacity=".8"')
    rect(gx - 20, 562, 40, 14, "#b23c27", 2.3, 4)
    # umbrella stand
    poly([(432, 716), (478, 716), (472, 800), (438, 800)], "#3b5a68", 2.5); line(438, 724, 443, 794, "#a9cddd", 1.5, .7)
    path("M446 716L438 640q-2 -14 10 -13", "none", 5, INK); path("M446 716L438 640q-2 -14 10 -13", "none", 2.4, "#a5673a")
    poly([(442, 716), (440, 664), (452, 716)], "#8f3b2a", 2); poly([(458, 716), (466, 650), (472, 716)], "#24404e", 2)
    # RETURNS slot cabinet
    box(510, 662, 124, 138, "#7c4a2c"); rect(528, 684, 88, 24, "#15100c", 2.2); line(530, 706, 614, 706, "#e0a468", 1.5)
    rect(524, 722, 96, 30, "#e8d6ae", 2, 2); text(572, 742, "RETURNS", 17, "#8f3420")
    path("M536 684l4 -9h58l4 9z", "#22282c", 2); rect(552, 768, 40, 7, "#c9a050", 1.6, 3)


# ---------------------------------------------------------------- shelves
SPINES = ["#8f3b2a", "#2f5b6b", "#c38b43", "#26313a", "#d9c9a2", "#5a6b45", "#6b2b38", "#3d7685", "#b9643a", "#1c252c", "#e0b060", "#41516b"]


def tapes(x, y, w, h):
    end = x + w
    while x < end - 8:
        tw = rnd.choice([12, 13, 14, 15])
        if x + tw > end: break
        if rnd.random() < .05:
            x += tw * 1.4; continue
        th = h - rnd.choice([3, 4, 6, 8]); c = rnd.choice(SPINES); yy = y + h - th
        lean = rnd.random() < .06
        add(f'<g transform="rotate({7 if lean else 0} {x:.1f} {y+h})">')
        rect(x, yy, tw, th, c, 1.7)
        flat(x + 1.2, yy + 1.5, 2.2, th - 3, "#fff", .28); flat(x + tw - 4, yy + 1, 3, th - 2, "#000", .28)
        lc = rnd.choice(["#efe2c4", "#efe2c4", "#e5b04c", "#d9583a", "#9fd0d8"])
        k = rnd.random()
        if k < .55:
            flat(x + 3.5, yy + th * .2, tw - 7, th * .5, lc)
            line(x + tw / 2, yy + th * .27, x + tw / 2, yy + th * .6, INK, 1.2, .7)
        elif k < .8:
            flat(x + 2, yy + 9, tw - 4, 6, lc); flat(x + 2, yy + th - 16, tw - 4, 5, lc)
        else:
            circ(x + tw / 2, yy + 12, 3, lc, 0, "none"); line(x + tw / 2, yy + 22, x + tw / 2, yy + th - 10, lc, 2)
        add('</g>')
        x += tw + (5 if lean else .6)


def cover(x, y, w, h, c1, c2):
    rect(x, y, w, h, c1, 2)
    k = rnd.randint(0, 3)
    if k == 0: circ(x + w / 2, y + h * .42, w * .28, c2, 1.2)
    elif k == 1: poly([(x + w / 2, y + 7), (x + w - 6, y + h * .66), (x + 6, y + h * .66)], c2, 1.2)
    elif k == 2:
        for i in range(4): flat(x + 3, y + h * (.2 + .13 * i), w - 6, 3.4, c2)
    else: path(f"M{x+4} {y+h*.7}q{w*.25} -{h*.5} {w*.45} -{h*.1}t{w*.4} {h*.05}v{h*.12}h-{w-9}z", c2, 1.2)
    flat(x + 4, y + h - 14, w - 8, 3.5, "#efe2c4"); flat(x + 8, y + h - 8, w - 16, 2, "#efe2c4", .7)
    flat(x + 1.5, y + 1.5, 2.2, h - 3, "#fff", .35)


def bay(x, w, label, col):
    top = 296
    poly([(x + w, top), (x + w + 16, top + 14), (x + w + 16, 806), (x + w, 812)], "#3a2316", 2.6)
    rect(x, top, w, 516, "#24160f", 3)
    rect(x, top, 12, 516, "#8a5a38", 2.4); rect(x + w - 12, top, 12, 516, "#6e452b", 2.4); line(x + 3, top + 4, x + 3, 806, "#ffcf9a", 1.6, .7)
    rect(x - 6, top - 14, w + 12, 18, "#8a5a38", 2.6); line(x - 3, top - 11, x + w + 3, top - 11, "#ffe0b8", 1.8, .9)
    for i in range(5):
        y = top + 14 + i * 98
        if i == 2:
            cx = x + 18
            while cx + 44 < x + w - 10:
                cover(cx, y + 12, 43, 70, *rnd.sample(SPINES[:9], 2)); cx += 48
        else:
            tapes(x + 14, y + 10, w - 28, 72)
        add(f'<rect x="{x+12}" y="{y-6}" width="{w-24}" height="26" fill="url(#under)"/>')
        rect(x + 10, y + 82, w - 20, 12, "#8a5a38", 2.2); line(x + 13, y + 85, x + w - 13, y + 85, "#ffcf9a", 1.5, .85)
        for t in range(3):
            tx = x + 34 + t * (w - 60) / 3 + rnd.randint(0, 14)
            rect(tx, y + 84, 24, 9, "#efe2c4", 1.1)
    rect(x + 34, top - 62, w - 68, 38, col, 2.6, 3); flat(x + 37, top - 59, w - 74, 3, "#fff", .4)
    text(x + w / 2, top - 35, label, 23, "#f7ead0", extra='letter-spacing="3"')
    line(x + 60, top - 24, x + 60, top - 14, INK, 4); line(x + w - 60, top - 24, x + w - 60, top - 14, INK, 4)


# ---------------------------------------------------------------- counter side
def posters():
    def frame(x, y, w, h, bg):
        flat(x + 6, y + 7, w, h, "#000", .28); rect(x - 5, y - 5, w + 10, h + 10, "#26343e", 2.5); rect(x, y, w, h, bg, 2)
    frame(1226, 196, 128, 186, "#1c3450")
    circ(1290, 282, 40, "#f0a04b", 1.8)
    for i in range(5): flat(1250, 286 + i * 8, 80, 2 + i * .8, "#1c3450")
    poly([(1226, 340), (1262, 304), (1282, 330), (1314, 298), (1354, 340)], "#0e1c2c", 1.6)
    text(1290, 224, "LASER", 22, "#ffd28a"); text(1290, 362, "COP II", 24, "#ff7b54"); text(1290, 376, "HE'S BACK. WITH LASERS.", 7.5, "#efe2c4")
    frame(1384, 196, 128, 186, "#5a1f22")
    path("M1412 340q-4 -64 36 -66q40 2 36 66z", "#7d9a6a", 2); circ(1434, 306, 8, "#f7ead0", 1.6); circ(1463, 306, 8, "#f7ead0", 1.6)
    circ(1435, 307, 3, INK, 0); circ(1462, 307, 3, INK, 0); path("M1430 326l6 -4 6 5 6 -5 6 5 6 -5 6 4", "none", 2)
    text(1448, 224, "MALL", 24, "#f7ead0"); text(1448, 250, "ZOMBIES", 21, "#e5b04c"); text(1448, 368, "50% OFF BRAINS", 11, "#f7ead0")
    frame(1542, 196, 104, 186, "#d9b878")
    path("M1542 318q30 -34 54 -10t50 -14v88h-104z", "#7b8f5a", 1.6); circ(1614, 262, 15, "#c2562f", 1.6)
    path("M1572 336h20l6 -15h14l8 15h10v14h-58z", "#8f3b2a", 1.8); circ(1582, 351, 6, INK, 1); circ(1616, 351, 6, INK, 1)
    text(1594, 222, "LAST", 18, "#5a2a20", "Liberation Serif"); text(1594, 241, "SUMMER", 18, "#5a2a20", "Liberation Serif")


def door_office():
    rect(1696, 206, 190, FLOOR - 206, "#3f2818", 3); rect(1710, 220, 162, FLOOR - 224, "#8f6240", 2.6)
    line(1714, 224, 1714, 796, "#ffd2a0", 1.8, .7)
    for y, h in ((240, 200), (560, 210)):
        rect(1730, y, 122, h, "#7d5234", 2.2); flat(1733, y + h - 5, 116, 3, "#ffcf9a", .4)
    rect(1734, 462, 114, 46, "#e8d6ae", 2.2, 2); text(1791, 482, "EMPLOYEES", 15, "#8f3420"); text(1791, 500, "ONLY", 15, "#8f3420")
    circ(1728, 544, 9, "#c9a050", 2.2); circ(1725, 541, 2.6, "#fff4cf", 0, "none")
    rect(1660, 470, 22, 34, "#d8cdb4", 2, 2); rect(1668, 480, 6, 13, "#8c8370", 1.3)       # switch
    # clock
    circ(1791, 160, 36, "#26343e", 2.6); circ(1791, 160, 30, "#efe2c4", 2)
    for i in range(12): add(f'<line x1="1791" y1="133" x2="1791" y2="138" stroke="{INK}" stroke-width="2" transform="rotate({i*30} 1791 160)"/>')
    line(1791, 160, 1778, 145, INK, 3.2); line(1791, 160, 1786, 137, INK, 2)


def back_shelf():
    rect(1216, 474, 440, 12, "#8a5a38", 2.4); line(1219, 477, 1653, 477, "#ffe0b8", 1.6, .9)
    for x in (1240, 1626): poly([(x, 486), (x + 8, 486), (x + 8, 514)], "#26343e", 2)
    # boom box
    box(1236, 408, 150, 66, "#6d2f22", 6); path("M1262 408v-12h98v12", "none", 6, INK); path("M1262 408v-12h98v12", "none", 2.6, "#9aa7ac")
    for x in (1264, 1358):
        circ(x, 444, 21, "#1b2329", 2.2); circ(x, 444, 14, "#38474f", 1.6); circ(x, 444, 5, "#9aa7ac", 1.4); path(f"M{x-15} 436q5 -11 14 -12", "none", 1.8, "#cfe6f0")
    rect(1291, 430, 40, 24, "#1b2329", 2); circ(1303, 442, 5, "#c9b98c", 1.2); circ(1319, 442, 5, "#c9b98c", 1.2)
    rect(1290, 416, 42, 8, "#f2c277", 1.4); line(1312, 416, 1312, 424, "#b8391f", 2)
    for i in range(4): rect(1292 + i * 10, 459, 8, 7, "#9aa7ac", 1.2)
    # popcorn tubs, trophy, film cans, plant
    for x, h in ((1410, 46), (1442, 38)):
        poly([(x - 14, 474 - h), (x + 14, 474 - h), (x + 10, 474), (x - 10, 474)], "#efe2c4", 2)
        for k in (-8, 0, 8): poly([(x + k - 2, 474 - h), (x + k + 3, 474 - h), (x + k * .7 + 2, 474), (x + k * .7 - 1, 474)], "#b8391f", 0, "none")
        for _ in range(9): circ(x + rnd.randint(-12, 12), 474 - h - rnd.randint(0, 9), 5, rnd.choice(["#f8e7b0", "#efd284"]), 1.3)
    for i in range(3):
        rect(1474, 461 - i * 13, 64, 13, "#8797a0", 2, 3); line(1478, 464 - i * 13, 1532, 464 - i * 13, "#e6f2f7", 1.4)
    path("M1562 424h26v10q0 14 -13 14t-13 -14z", "#d1a34c", 2); rect(1571, 448, 8, 14, "#a77c30", 1.8); rect(1560, 461, 30, 13, "#3f2818", 2)
    path("M1562 428q-10 2 0 13M1588 428q10 2 0 13", "none", 2.6, "#8a6428"); line(1567, 427, 1567, 440, "#fff4cf", 2)
    poly([(1608, 448), (1644, 448), (1638, 474), (1614, 474)], "#2f5b6b", 2.2)
    for dx, dy in ((-34, 6), (-24, -22), (-6, -36), (14, -34), (30, -16), (38, 8)):
        path(f"M1626 448q{dx*.3:.0f} {dy-10} {dx} {dy}q{-dx*.2:.0f} {-dy*.2+6:.0f} {-dx} {-dy}z", "#547a4c", 1.8)


def counter():
    L, R, T = 1176, 1690, 640
    ell(1440, 868, 300, 26, "#000", .5, 'filter="url(#b8)"')
    poly([(L - 8, T), (R + 8, T), (R + 26, T + 34), (L - 26, T + 34)], "#b98350", 3)          # top
    line(L - 6, T + 3, R + 6, T + 3, "#ffe0b8", 1.6, .7)
    rect(L - 26, T + 34, R - L + 52, 16, "#8a5a38", 2.8); line(L - 23, T + 37, R + 23, T + 37, "#ffe9c8", 2, .95)
    rect(L - 12, T + 50, R - L + 24, 172, "#26495a", 3)                                        # front
    flat(L - 10, T + 52, R - L + 20, 16, "#000", .4)
    n = 4; pw = (R - L + 24) / n
    for i in range(n):
        x = L - 12 + i * pw
        rect(x + 12, T + 76, pw - 24, 122, "#2f586b", 2.3); line(x + 15, T + 79, x + pw - 15, T + 79, "#8cc0d2", 1.5, .75)
        line(x + 15, T + 80, x + 15, T + 194, "#8cc0d2", 1.4, .5)
    rect(L - 14, T + 208, R - L + 28, 16, "#17242d", 2.6)
    rect(L + 146, T + 92, 222, 86, "#efe2c4", 2.5, 3)                                          # sign
    rect(L + 152, T + 98, 210, 74, "none", 1.6, 2, "#b8391f")
    text(L + 257, T + 127, "BE KIND,", 25, "#b8391f"); text(L + 257, T + 158, "PLEASE REWIND", 23, "#26495a")
    for x, y, c, a in ((L + 24, T + 96, "#e5b04c", -4), (L + 72, T + 110, "#d9583a", 5), (R - 104, T + 100, "#9fd0d8", 3)):
        add(f'<g transform="rotate({a} {x+20} {y+20})">'); rect(x, y, 42, 54, c, 1.8)
        for i in range(4): line(x + 6, y + 14 + i * 9, x + 36 - (i % 2) * 10, y + 14 + i * 9, INK, 1.6, .6)
        circ(x + 21, y + 4, 2.6, "#b8391f", 1); add('</g>')


def counter_props():
    y = 660
    # terminal
    ell(1262, y, 74, 6, "#000", .35)
    box(1196, y - 22, 132, 22, "#cbbf9f", 3); rect(1262, y - 15, 54, 5, "#4a4538", 1.4); circ(1210, y - 11, 3, "#7ff09a", 1)
    rect(1242, y - 30, 40, 9, "#a89c7e", 2)
    path(f"M1200 {y-126}q0 -8 8 -8h108q8 0 8 8v88q0 8 -8 8h-108q-8 0 -8 -8z", "#d8ccab", 2.8)
    flat(1300, y - 132, 22, 100, "#000", .2); line(1206, y - 131, 1318, y - 131, "#fff", 2, .8)
    rect(1212, y - 122, 88, 74, "#0b2217", 2.6, 9)
    for i, s in enumerate(["RAY'S RENTALS", "&gt; SEARCH", "TITLE: ________", "3 RESULTS", "&gt; _"]):
        text(1219, y - 105 + i * 12.5, s, 7.6, "#79f7a0", "Liberation Mono", "start")
    path(f"M1220 {y-114}q30 -6 60 -2", "none", 2.4, "#d8ffe6", 'opacity=".5"')
    circ(1312, y - 60, 4, "#8c8370", 1.4); circ(1312, y - 74, 4, "#8c8370", 1.4)
    poly([(1192, y + 8), (1318, y + 8), (1326, y + 26), (1184, y + 26)], "#d8ccab", 2.3)       # keyboard
    for r in range(3):
        for k in range(14): rect(1197 - r * 2.5 + k * (8.5 + r * .3), y + 11 + r * 5, 6.4, 3.4, "#efe6cb", .8)
    # returned tapes
    for i, c in enumerate(("#26313a", "#1c252c", "#8f3b2a", "#26313a", "#2f5b6b", "#1c252c")):
        x = 1346 + rnd.randint(-5, 5); yy = y + 4 - i * 13
        rect(x, yy, 80, 13, c, 2, 1); flat(x + 14, yy + 3, 44, 7, "#efe2c4"); line(x + 18, yy + 6.5, x + 48, yy + 6.5, INK, 1.2, .8); line(x + 2, yy + 1.8, x + 78, yy + 1.8, "#fff", 1.2, .5)
    # sports-car tape rewinder
    x = 1458; yy = y + 18
    ell(x + 52, yy + 1, 60, 5, "#000", .4)
    path(f"M{x} {yy-6}q-2 -14 10 -16l22 -4 20 -15h30l18 15q12 2 12 12l-2 9z", "#c23c26", 2.6)
    path(f"M{x+38} {yy-27}l16 -11h10v11zM{x+69} {yy-27}v-11h12l13 11z", "#1c3440", 1.8); path(f"M{x+6} {yy-17}l28 -5h72", "none", 1.8, "#ffc0a0")
    for cx in (x + 24, x + 88): circ(cx, yy - 5, 9.5, "#171c20", 2); circ(cx, yy - 5, 4.6, "#c8d2d6", 1.2)
    circ(x + 6, yy - 13, 3, "#ffe9a8", 1.2)
    # register
    x = 1566
    ell(x + 48, y + 2, 66, 6, "#000", .35)
    box(x - 6, y - 24, 112, 26, "#5b3a27", 2); rect(x + 38, y - 14, 24, 6, "#c9a050", 1.6, 2)
    path(f"M{x} {y-24}l8 -58h84l8 58z", "#8b979c", 2.7); path(f"M{x+88} {y-81}l5 0 7 56h-14z", "#4d585e", 0)
    for r in range(4):
        for k in range(5): circ(x + 20 + k * 14 - r, y - 70 + r * 12, 4.4, "#efe2c4" if k < 4 else "#d9583a", 1.4)
    rect(x + 14, y - 112, 72, 30, "#5b676d", 2.5, 5); rect(x + 21, y - 106, 58, 18, "#14201a", 1.8); text(x + 50, y - 92, "$2.50", 14, "#ffcf6b", "Liberation Mono")
    line(x + 18, y - 109, x + 82, y - 109, "#e6f2f7", 1.6)
    # lamp
    lx = 1450
    rect(lx - 3, y - 62, 6, 62, "#a77c30", 1.8); ell(lx, y - 1, 21, 6, "#6b4c1e", 1, f'stroke="{INK}" stroke-width="2"')
    poly([(lx - 13, y - 104), (lx + 13, y - 104), (lx + 30, y - 58), (lx - 30, y - 58)], "#ffb45e", 2.4)
    flat(lx - 28, y - 63, 56, 4, "#fff3cf", .9)
    # mug
    rect(1672, y - 18, 19, 24, "#e8d6ae", 2, 3); path("M1691 648q10 2 0 12", "none", 3); flat(1674, y - 9, 15, 5, "#b8391f")
    path("M1677 634q-6 -9 0 -16t0 -15M1685 634q-6 -9 0 -16", "none", 2, "#fff", 'opacity=".3"')


def island():
    """Low bargain bin in the middle of the floor."""
    ell(890, 944, 190, 20, "#000", .5, 'filter="url(#b8)"')
    poly([(742, 834), (1038, 834), (1058, 858), (722, 858)], "#2a1a11", 2.8)
    x = 742
    while x < 1024:
        w = rnd.choice([24, 28, 32]); h = rnd.randint(16, 38)
        add(f'<g transform="rotate({rnd.randint(-12,12)} {x+12} 850)">'); cover(x, 856 - h, w, h + 18, *rnd.sample(SPINES, 2)); add('</g>'); x += w * .74
    rect(716, 856, 348, 84, "#a5482c", 3); line(719, 860, 1061, 860, "#ffc79a", 2.2, .95); flat(1010, 859, 52, 79, "#000", .2)
    for i in range(9): poly([(716 + i * 40, 926), (736 + i * 40, 926), (726 + i * 40, 940), (706 + i * 40, 940)] if i else [(716, 926), (736, 926), (726, 940), (716, 940)], "#e5b04c", 0, "none")
    rect(716, 856, 348, 84, "none", 3)
    text(890, 906, "PREVIOUSLY VIEWED $4.99", 23, "#f7ead0")


def foreground():
    # dark shelf end, left
    poly([(-10, 470), (86, 500), (86, 1090), (-10, 1090)], "#1a110c", 3.5); line(83, 504, 83, 1080, "#c98a55", 2, .7)
    for i in range(5):
        y = 530 + i * 112
        poly([(-10, y - 14), (74, y + 8), (74, y + 88), (-10, y + 92)], "#0e0a08", 2.4)
        for k in range(5):
            x = -8 + k * 16
            poly([(x, y + 4 + k * 3), (x + 14, y + 7 + k * 3), (x + 14, y + 87), (x, y + 89)], ["#2a1a18", "#16252d", "#33261a", "#12181c", "#2c2c22"][(k + i) % 5], 1.8)
    # leaves, right
    for dx, dy, r in ((-150, -150, 0), (-190, -70, 0), (-60, -240, 0), (-110, -200, 0), (-20, -270, 0), (-200, 0, 0)):
        path(f"M1900 1090Q{1900+dx*.35:.0f} {1090+dy*1.1:.0f} {1900+dx} {1090+dy}Q{1900+dx*.25:.0f} {1090+dy*.6:.0f} 1920 1090z", "#152a22", 3)
        path(f"M1905 1090Q{1900+dx*.32:.0f} {1090+dy*.9:.0f} {1900+dx} {1090+dy}", "none", 1.6, "#4c7a63")


# ---------------------------------------------------------------- light
def wall_wash():
    add('<g style="mix-blend-mode:screen">')
    for x in (330, 850, 1370):
        add(f'<polygon points="{x+10},130 {x+370},130 {x+500},470 {x-120},470" fill="url(#beam)" filter="url(#b30)"/>')
    add('</g>')


def shade():
    add('<g style="mix-blend-mode:multiply">')
    add('<rect width="1920" height="1080" fill="url(#dark)"/>')
    add('<rect y="800" width="1920" height="280" fill="url(#floorDark)"/>')
    add('<rect width="1920" height="1080" fill="url(#vig)"/>')
    add('</g>')


def glow(cx, cy, rx, ry, c, op):
    gid = f"g{len(out)}"
    add(f'<radialGradient id="{gid}"><stop offset="0" stop-color="{c}" stop-opacity="{op}"/><stop offset=".45" stop-color="{c}" stop-opacity="{op*.32:.3f}"/>'
        f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#{gid})"/>')


def lights():
    add('<g style="mix-blend-mode:screen">')
    for x in (330, 850, 1370):
        glow(x + 190, 133, 300, 60, "#bfeaff", .7)
        rect(x + 12, 128, 356, 11, "#ffffff", 0, 6, "none", 'filter="url(#b4)"')
    glow(1450, 590, 270, 210, "#ff9a3c", .85); glow(1450, 604, 80, 60, "#ffe0a0", .9)
    glow(1256, 575, 130, 100, "#46e07f", .34)
    glow(512, 262, 190, 110, "#ff6a48", .42); glow(512, 280, 130, 60, "#55d6ff", .35)
    glow(344, 366, 70, 60, "#ffd48a", .7); glow(457, 610, 90, 50, "#ff9f4a", .5)
    glow(960, 900, 900, 130, "#ff9a55", .18); glow(1500, 880, 420, 80, "#ff9a3c", .32); glow(430, 850, 330, 60, "#6fc4e8", .2)
    add('</g>')


DEFS = '''<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset=".08" stop-color="#d9dcd3"/><stop offset=".3" stop-color="#c9b999"/><stop offset=".55" stop-color="#a38a68"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4b2f"/><stop offset="1" stop-color="#4d2e1e"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a2540"/><stop offset=".75" stop-color="#1f527a"/><stop offset="1" stop-color="#35719a"/></linearGradient>
<linearGradient id="under" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".75"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
<linearGradient id="dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f97a8"/><stop offset=".15" stop-color="#e6f0f4"/><stop offset=".4" stop-color="#8e9bab"/><stop offset=".74" stop-color="#626d80"/><stop offset="1" stop-color="#6d7384"/></linearGradient>
<linearGradient id="floorDark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d6474"/><stop offset=".35" stop-color="#aaa3a8"/><stop offset="1" stop-color="#4c5566"/></linearGradient>
<radialGradient id="vig" cx=".52" cy=".48" r=".72"><stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#3c4a5e"/></radialGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfefff" stop-opacity=".5"/><stop offset="1" stop-color="#cfefff" stop-opacity="0"/></linearGradient>
<filter id="b4" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="b8" x="-20%" y="-100%" width="140%" height="300%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="b30" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="26"/></filter>
</defs>'''


def build():
    room(); wall_wash(); carpet(); front()
    bay(668, 226, "COMEDY", "#b8562f"); bay(918, 226, "HORROR", "#6b2b38")
    posters(); door_office(); back_shelf(); tubes()
    counter(); counter_props(); island(); foreground()
    shade(); lights()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'stroke-linejoin="round" stroke-linecap="round" style="isolation:isolate">{DEFS}{"".join(out)}</svg>')


if __name__ == "__main__":
    with open(sys.argv[1], "w") as fh:
        fh.write(build())
