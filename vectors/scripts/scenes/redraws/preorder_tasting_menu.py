from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import badge, panel, turned

DESCRIPTION = "A covered cloche on a plate waits beside a standing tasting-menu card, with a clock badge for the booked date."


def draw(s):
    m = panel(s, 0, 0, 0, 46, 70, 2.4, 2)
    m.rows(9, 58, (28,), 5)
    for j in range(5):
        m.line([(12, 48 - j*8), (34, 48 - j*8)], BOLD if j == 2 else DETAIL)
    turned(s, [(36, 0), (36, 1.5), (30, 3), (.1, 3)], 72, 44, 0)
    turned(s, [(28, 3), (27, 12), (22, 24), (12, 32), (.1, 34)], 72, 44, 0)
    turned(s, [(3.5, 34), (4, 38), (.1, 39)], 72, 44, 0)
    s.line([(72 + 28*__import__("math").cos(a/57.3), 44 + 28*__import__("math").sin(a/57.3), 4) for a in range(-45, 136, 10)], DETAIL)
    badge(s, "clock", 112, 76, 16, 13)
