from geometry import BOLD, DETAIL
from scenes.redraws._s6 import picture, sheet

DESCRIPTION = "A printer's loupe stands over the colour bar of a press proof with crop marks, magnifying one patch in bold."


def draw(s):
    f = sheet(s, 0, 0, 0, 120, 90, .8)
    picture(f, 12, 12, 56, 44)
    f.rows(78, 16, (30, 24, 28, 20, 26), 6)
    for u, v in ((6, 6), (114, 6), (6, 84), (114, 84)):
        f.line([(u - 5 if u < 60 else u + 5, v), (u, v)], DETAIL)
        f.line([(u, v - 5 if v < 45 else v + 5), (u, v)], DETAIL)
    for i in range(10):
        f.box(12 + i*9, 66, 8, 8, 0, DETAIL)
    cx, cy = 69, 70
    s.ring(cx, cy, .8, 18, 18, 20, 2.4)
    s.ring(cx, cy, 20.8, 19.5, 19.5, 4, 3.6)
    from scenes.redraws._s6 import Face
    top = Face(s, (cx, cy, 24.85))
    top.box(-9, -9, 18, 18, 0, BOLD)
    top.line([(-9, 0), (9, 0)], BOLD)
    top.line([(0, -9), (0, 9)], BOLD)
