from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import Plane, line, plate, rrect

DESCRIPTION = "A desk calculator with a sloped display shows an amount above its key grid, an outward arrow badge sending the quote."


def draw(s):
    s.box(0, 0, 0, 64, 92, 10, 6)
    for c in range(4):
        for r in range(5):
            ink = BOLD if (c, r) == (3, 0) else EDGE
            h = 18 if (c, r) == (3, 0) else 9
            if (c, r) == (3, 1):
                continue
            s.box(6 + c*14, 72 - r*13 - (9 if (c, r) == (3, 0) else 0) + 0, 10, 10, h, 2.4, 1.5, ink)
    a = radians(20)
    screen = Plane((4, 26, 10), (1, 0, 0), (0, -cos(a), sin(a)), (0, sin(a), cos(a)))
    plate(s, screen, 0, 0, 56, 22, 5, 3)
    rrect(s, screen, 4, 4, 48, 14, 1.5, EDGE)
    for k in range(5):
        line(s, screen, [(18 + k*6, 7), (18 + k*6, 15)], BOLD if k >= 3 else DETAIL)
    line(s, screen, [(14, 7), (14, 9)], DETAIL)
    badge(s, "arrow", 76, 58, 18, 12)
