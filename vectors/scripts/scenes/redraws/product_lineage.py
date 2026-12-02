from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import Face, block, front, slab
from scenes.redraws._kit import arrow

DESCRIPTION = "Three generations of a speaker stand on a display plinth, boxy to slim to a bold cylinder, a turning arrow beneath them."


def draw(s):
    slab(s, 0, 0, 0, 170, 60, 8, 2)
    block(s, 10, 14, 8, 40, 30, 56, 2)
    f = front(s, 10, 44, 8)
    f.oval(20, 16, 11, 11, EDGE)
    f.oval(20, 16, 4, 4, DETAIL)
    f.oval(20, 42, 5, 5, EDGE)
    block(s, 68, 18, 8, 30, 22, 64, 6)
    g = front(s, 68, 40, 8)
    g.oval(15, 18, 9, 9, EDGE)
    g.oval(15, 44, 4, 4, EDGE)
    s.disk(134, 30, 8, 17, 17, 70, BOLD)
    Face(s, (134, 30, 78)).oval(0, 0, 11, 11, DETAIL)
    for k in range(8):
        s.line([(134 + 17*__import__("math").cos(a/57.3), 30 + 17*__import__("math").sin(a/57.3), 16 + k*7) for a in range(-40, 131, 10)], DETAIL)
    arrow(s, [(20, 54, 8.1), (110, 54, 8.1), (130, 54, 8.1)], DETAIL, 5)
