from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "Five saved revisions stand in a desk file sorter, each with an index tab further along, and a clock badge on the newest."


def draw(s):
    s.box(0, 0, 0, 100, 110, 8, 2)
    from scenes.redraws._s9 import Frame
    for k in range(5):
        y = 10 + k*20
        f = Frame(s, (6, y, 8), (1, 0, 0), (0, 0, 1))
        f.plate([(0, 0), (88, 0), (88, 70), (8 + k*14 + 22, 70), (6 + k*14 + 22, 76), (8 + k*14, 76), (6 + k*14, 70), (0, 70)], 1, BOLD if k == 4 else EDGE)
        f.rules(8, 56, [60, 50], 6, GUIDE)
    s.box(0, 100, 0, 100, 10, 30, 1)
    badge(s, "clock", 92, 104, 70, 11)
