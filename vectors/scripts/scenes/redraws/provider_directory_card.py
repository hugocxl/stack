from math import cos, radians, sin
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, panel, prism

DESCRIPTION = "A rotary card file on its stand holds provider cards around its drum, one card flipped up front in bold."


def disc(s, x, cy, cz, r, t):
    prism(s, [(x, cy + r*cos(radians(a)), cz + r*sin(radians(a))) for a in range(0, 360, 10)], (t, 0, 0), EDGE, sharp=False)


def draw(s):
    block(s, -6, -8, 0, 116, 60, 5, 3)
    cy, cz = 22, 44
    disc(s, 0, cy, cz, 26, 4)
    for x in (2, 98):
        block(s, x, cy - 4, 5, 4, 8, cz - 5)
    for k, a in enumerate((150, 125, 100, 80, 60, 38)):
        y0, z0 = cy + 14*cos(radians(a)), cz + 14*sin(radians(a)) - 18
        c = panel(s, 8, y0 + 18, z0, 88, 34 + k % 2*2, .6, 2)
        c.rows(28, 26, (30,), 5)
    c = panel(s, 8, cy + 30, cz - 4, 88, 40, .8, 2, BOLD)
    c.box(6, 12, 16, 18, 2, DETAIL)
    c.rows(28, 28, (40, 30, 44), 6)
    disc(s, 100, cy, cz, 26, 4)
    disc(s, 104, cy, cz, 6, 10)
