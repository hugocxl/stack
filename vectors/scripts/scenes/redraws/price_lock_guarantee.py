from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import padlock, prism

DESCRIPTION = "A bold padlock is snapped through the eyelet of a paper price tag, holding the quoted price in place."


def draw(s):
    tag = [(30, 30, 0), (100, 30, 0), (112, 46, 0), (100, 62, 0), (30, 62, 0)]
    prism(s, tag, (0, 0, 1), EDGE)
    s.line([(40 + a, 46 + b, 1.05) for a, b in ((0, -16), (0, 16))], DETAIL)
    for k in range(3):
        s.line([(54, 38 + k*8, 1.05), (88 - k*10, 38 + k*8, 1.05)], DETAIL)
    s.ring(100, 46, 1, 3.4, 3.4, .2, 1)
    padlock(s, 112, 58, 0, 36, 30, 12, BOLD)
    s.tube([(100, 46, 1.2), (118, 46, 1.2), (124, 52, 8)], .5, EDGE)
