from math import cos, radians, sin
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import slab, tube

DESCRIPTION = "A primary database drum in bold feeds two replica drums by cables on a shared rack base."


def drum(s, x, y, n, ink=EDGE):
    for k in range(n):
        s.disk(x, y, 4 + k*14, 20, 20, 12, ink)
        s.line([(x + 20*cos(radians(a)), y + 20*sin(radians(a)), 4 + k*14 + 6) for a in range(-40, 131, 10)], DETAIL)
        s.disk(x + 14, y + 14, 4 + k*14 + 6, .9, .9, .9, ink)


def draw(s):
    slab(s, -30, -30, 0, 160, 110, 4, 3)
    drum(s, 0, 0, 3, BOLD)
    tube(s, [(14, 16, 18), (40, 40, 18), (70, 50, 12)], 1.4, EDGE)
    tube(s, [(16, 12, 24), (60, 14, 24), (100, 10, 12)], 1.4, EDGE)
    drum(s, 100, 10, 2)
    drum(s, 70, 50, 2)
