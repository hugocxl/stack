from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import ground, line, rod_x

DESCRIPTION = "Three envelopes ride a conveyor belt in a row toward a forward arrow at its end, the lead envelope in bold."


def envelope(s, x, y, z, ink=EDGE):
    s.box(x, y, z, 26, 18, 3, 1.5, ink)
    top = ground(x, y + 18, z + 3)
    line(s, top, [(1, 17), (13, 8), (25, 17)], DETAIL)


def draw(s):
    s.box(0, 0, 8, 150, 26, 6, 6)
    for x in (12, 38, 64, 90, 116, 140):
        s.disk(x, 26.2, 9, 0, 0, 0)
    for x in (8, 142):
        s.box(x - 3, 2, 0, 6, 4, 8, 1, DETAIL)
        s.box(x - 3, 20, 0, 6, 4, 8, 1, DETAIL)
    front_side = [(0, 26, 11), (150, 26, 11)]
    s.line(front_side, DETAIL)
    for i, x in enumerate((12, 52, 92)):
        envelope(s, x, 4, 14, BOLD if i == 2 else EDGE)
    arrow(s, [(130, 13, 14.1), (162, 13, 14.1)], EDGE, head=7)
