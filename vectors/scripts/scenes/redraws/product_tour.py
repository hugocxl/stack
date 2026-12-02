from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, tilted

DESCRIPTION = "A tour map board on a stand plots a dotted route through four numbered stops, the next stop in bold."


def draw(s):
    for x in (10, 90):
        block(s, x - 3, 0, 0, 6, 6, 40)
    block(s, 0, -6, 0, 100, 18, 3, 2)
    b = tilted(s, -4, 6, 36, 108, 70, 24, 4, 3)
    b.box(5, 5, 98, 60, 2, DETAIL)
    for u, v, w, h in ((12, 12, 24, 16), (44, 40, 30, 18), (78, 14, 18, 26)):
        b.box(u, v, w, h, 3, DETAIL)
    stops = [(16, 50), (40, 22), (66, 30), (88, 52)]
    b.line(stops, BOLD, dashed=True)
    for i, (u, v) in enumerate(stops):
        b.oval(u, v, 4.2, 4.2, BOLD if i == 2 else EDGE)
        if i == 2:
            b.oval(u, v, 1.6, 1.6, BOLD)
