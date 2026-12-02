from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, prism, tube

DESCRIPTION = "A clothing rail holds three hangers with the same shirt in plain, striped and dotted variants, the striped one in bold."


def shirt(s, x, y, z, ink):
    o = [(-14, 0), (14, 0), (14, 24), (22, 18), (26, 26), (12, 38), (4, 38), (0, 34), (-4, 38), (-12, 38), (-26, 26), (-22, 18), (-14, 24)]
    pts = [(x + u, y, z + v) for u, v in o]
    prism(s, pts[::-1], (0, -2, 0), ink, sharp=False)
    return lambda pts2, k=DETAIL: s.line([(x + u, y + .05, z + v) for u, v in pts2], k)


def draw(s):
    for x in (0, 150):
        block(s, x - 2, -14, 0, 4, 28, 3, 1)
        tube(s, [(x, 0, 3), (x, 0, 100)], 1.6, EDGE)
    tube(s, [(0, 0, 100), (150, 0, 100)], 1.6, EDGE)
    for i, ink in enumerate((EDGE, BOLD, EDGE)):
        x = 30 + i*45
        s.line([(x, 1, 100), (x + 3, 1, 103), (x, 1, 106), (x - 3, 1, 103)], EDGE)
        s.line([(x, 1, 100), (x, 1, 96), (x - 20, 1, 86), (x + 20, 1, 86), (x, 1, 96)], EDGE)
        line = shirt(s, x, 3, 48, ink)
        if i == 1:
            for k in range(5):
                line([(-14, 5 + k*6), (14, 5 + k*6)], BOLD)
        if i == 2:
            for a, b in ((-6, 8), (6, 14), (-4, 22), (8, 28), (0, 16)):
                line([(a, b), (a + .8, b)], EDGE)
