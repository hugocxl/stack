from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow, badge
from scenes.redraws._s2 import front, line

DESCRIPTION = "Two columned bank buildings stand on a shared ground plate, a bold ground arrow running from one to the other with a clock badge above it."


def bank(s, x, y):
    s.box(x, y, 0, 46, 34, 4, 1)
    s.box(x + 3, y + 3, 4, 40, 28, 3, 1)
    for k in range(4):
        s.disk(x + 9 + k*9.3, y + 26, 7, 2.2, 2.2, 22, EDGE)
    s.box(x + 5, y + 5, 7, 36, 18, 22, 1, DETAIL)
    s.box(x + 1, y + 1, 29, 44, 32, 4, 1)
    s.face([(x + 1, y + 33, 33), (x + 45, y + 33, 33), (x + 23, y + 33, 44)])
    s.face([(x + 23, y + 1, 44), (x + 45, y + 1, 33), (x + 45, y + 33, 33), (x + 23, y + 33, 44)])
    f = front(x, y + 33, 33)
    line(s, f, [(8, 2.5), (38, 2.5)], DETAIL)


def draw(s):
    s.box(-6, -6, -4, 172, 52, 4, 5, DETAIL)
    bank(s, 0, 0)
    bank(s, 114, 0)
    arrow(s, [(52, 40, 0), (106, 40, 0)], BOLD, head=8)
    badge(s, "clock", 80, 20, 30, 13)
