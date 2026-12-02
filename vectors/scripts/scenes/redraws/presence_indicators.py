from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import panel

DESCRIPTION = "A wall in-and-out board lists the team in rows, each slider magnet set to in or out, the live one in bold."


def draw(s):
    b = panel(s, 0, 0, 0, 120, 92, 4, 2)
    b.box(4, 4, 112, 84, 0, DETAIL)
    b.line([(70, 4), (70, 76)], DETAIL)
    b.line([(94, 4), (94, 76)], DETAIL)
    b.rows(76, 82, (14,), 5)
    b.rows(98, 82, (12,), 5)
    for j, state in enumerate((0, 1, 1, 0, 1, 0)):
        v = 66 - j*11.5
        b.oval(14, v, 3.6, 3.6, DETAIL)
        b.line([(22, v + 1.5), (54, v + 1.5)], DETAIL)
        b.line([(22, v - 2), (44, v - 2)], DETAIL)
        b.line([(72, v), (114, v)], DETAIL)
        u = 76 if state else 100
        b.raise_(u, v - 3.5, 12, 7, 2.4, 3.5, BOLD if j == 2 else EDGE)
