from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import badge, block, front, panel, side, tube

DESCRIPTION = "A sealed product box with a reserved tag tied to its corner waits on the stock shelf, beside a clock badge."


def draw(s):
    b = block(s, 0, 0, 0, 80, 60, 56)
    b.line([(40, 0), (40, 60)], DETAIL)
    b.box(34, 0, 12, 60, 0, DETAIL)
    f = front(s, 0, 60, 0)
    f.box(12, 14, 40, 26, 2, DETAIL)
    f.line([(18, 27), (46, 27)], DETAIL)
    side(s, 80, 60, 0).box(10, 30, 20, 14, 1, DETAIL)
    tube(s, [(80, 60, 56), (80, 70, 56), (80, 70, 30)], .5, EDGE)
    t = panel(s, 80, 70, 14, 22, 16, .8, 1, BOLD)
    t.oval(4, 12, 1.4, 1.4, BOLD)
    t.line([(6, 6), (18, 6)], BOLD)
    badge(s, "clock", 120, 60, 20, 13)
