from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import BOLD, DETAIL, EDGE

DESCRIPTION = 'An unfolded pocket map lies open with a dotted walking route between two columned museum buildings standing on it.'


def draw(s):
    a = radians(12)
    pw, d = 52, 100
    x = 0
    for k in range(3):
        if k % 2 == 0:
            f = F(s, (x, d, 0), (cos(a), 0, sin(a)), (0, -1, 0))
        else:
            f = F(s, (x, d, pw*sin(a)), (cos(a), 0, -sin(a)), (0, -1, 0))
        f.face([(0, 0), (pw, 0), (pw, d), (0, d)])
        f.line([(0, 50 + k*4), (pw, 54 + k*4)], GUIDE)
        f.line([(20, 0), (24, d)], GUIDE)
        x += pw*cos(a)
    route = [(18, 74), (40, 64), (60, 70), (84, 50), (110, 40), (136, 30)]
    s.line([(px, py, 1 + (px % 104)*0) for px, py in []], DETAIL)
    for i in range(len(route) - 1):
        (x0, y0), (x1, y1) = route[i], route[i + 1]
        for t in (0, .33, .66):
            px, py = x0 + (x1 - x0)*t, y0 + (y1 - y0)*t
            k = int(px // (pw*cos(a)))
            lx = px - k*pw*cos(a)
            h = lx*sin(a)/cos(a) if k % 2 == 0 else (pw*cos(a) - lx)*sin(a)/cos(a)
            s.ellipse(px, d - py, h + .3, 1.3, 1.3, BOLD)
    def museum(cx, cy, ink):
        h0 = 0
        block(s, cx, cy, 2, 30, 22, 3, ink)
        for k in range(4):
            s.tube([(cx + 4 + k*7.3, cy + 19, 5), (cx + 4 + k*7.3, cy + 19, 21)], 1.4, ink)
        block(s, cx - 1, cy - 1, 21, 32, 24, 3, ink)
        s.face([(cx - 1, cy + 23, 24), (cx + 31, cy + 23, 24), (cx + 15, cy + 23, 32)], ink)
        s.face([(cx + 31, cy - 1, 24), (cx + 31, cy + 23, 24), (cx + 31, cy + 11, 32), ], ink) if False else None
        s.face([(cx - 1, cy - 1, 24), (cx + 31, cy - 1, 24), (cx + 15, cy - 1, 32)], ink) if False else None
        s.face([(cx + 15, cy - 1, 32), (cx + 15, cy + 23, 32), (cx + 31, cy + 23, 24), (cx + 31, cy - 1, 24)], ink)
    museum(4, 6, EDGE)
    museum(122, 54, BOLD)


# Shared with other figures.
FOLDS = ((0, 3), (26, 0), (55, 9), (84, 1))


def map_point(x, y):
    for (a, h0), (b, h1) in zip(FOLDS, FOLDS[1:]):
        if x <= b:
            return x, y, h0 + (x - a) * (h1 - h0) / (b - a)
    raise ValueError("Point exceeds the right edge of the folded map")


def folded_map(s):
    for (a, _), (b, _) in zip(FOLDS, FOLDS[1:]):
        s.face([map_point(a, 0), map_point(b, 0), map_point(b, 56), map_point(a, 56)])


def museum(s, x, y):
    def stroke(points, ink):
        s.line([map_point(x + a * .68 + b * .57, y - a * .54 + b * .57) for a, b in points], ink)

    stroke([(-9, -1), (0, -10), (9, -1), (-9, -1)], EDGE)
    stroke([(-9, 8), (9, 8)], EDGE)
    for a in (-5.5, 0, 5.5):
        stroke([(a, -.5), (a, 7.5)], EDGE)
    stroke([(-9, 10), (9, 10)], DETAIL)
