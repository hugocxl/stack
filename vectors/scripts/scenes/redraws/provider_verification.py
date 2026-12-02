from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import circle, panel, prism

DESCRIPTION = "A framed licence certificate hangs on a wall, its ribboned seal and check drawn in bold."


def draw(s):
    panel(s, -14, 0, -10, 136, 100, 3)
    f = panel(s, 0, 7, 0, 104, 76, 6, 1)
    f.box(6, 6, 92, 64, 0, DETAIL)
    f.rows(26, 60, (52,), 5)
    f.rows(18, 50, (68, 60, 66, 40), 6)
    f.line([(14, 16), (44, 16)], DETAIL)
    prism(s, [(74, 8, 4), (80, 8, 4), (80, 8, 22), (77, 8, 18), (74, 8, 22)][::-1], (0, -.6, 0), BOLD)
    prism(s, [(82, 8, 4), (88, 8, 4), (88, 8, 22), (85, 8, 18), (82, 8, 22)][::-1], (0, -.6, 0), BOLD)
    seal = [(81 + a, 8.2, 24 + b) for a, b in circle(10)]
    prism(s, seal, (0, -1, 0), BOLD, sharp=False)
    for a, b in ():
        pass
    s.line([(81 + u, 8.3, 24 + v) for u, v in ((-5, 0), (-1.5, -4), (5, 4))], BOLD)
