from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import drum, ground, rows

DESCRIPTION = "Two ground arrows lead from a root database drum to two derived stacks of data records."


def records(s, x, y, ink=EDGE):
    for i in range(3):
        s.box(x, y, i*5, 34, 26, 4, 2, ink if i == 2 else EDGE)
    rows(s, ground(x, y + 26, 14), 6, 20, (20, 14, 17), 5)


def draw(s):
    drum(s, 0, 0, 0, 22, 14)
    arrow(s, [(26, 0, 0), (56, 0, 0)], BOLD, head=8)
    arrow(s, [(0, 26, 0), (0, 50, 0)], BOLD, head=8)
    records(s, 74, -13)
    records(s, -17, 68)
