from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, hcyl, slab

DESCRIPTION = "A surveyor's theodolite on a tripod sights along a staked boundary line, the corner stake in bold."


def draw(s):
    g = slab(s, -20, -20, 0, 150, 120, 1, 0)
    g.line([(10, 100), (130, 100)], BOLD, dashed=True)
    g.line([(130, 100), (130, 10)], DETAIL, dashed=True)
    for x, y in ((-10, 80), (110, 80), (110, -10)):
        block(s, x, y, 1, 4, 4, 12, 0, BOLD if (x, y) == (110, 80) else EDGE)
    for dx, dy in ((-16, -6), (14, -8), (2, 16)):
        s.tube([(40 + dx, 40 + dy, 1), (40, 40, 58)], 1.4, EDGE)
    block(s, 30, 30, 58, 20, 20, 4, 2)
    block(s, 34, 34, 62, 12, 12, 14, 1)
    hcyl(s, 26, 40, 72, 4, 28, "x")
