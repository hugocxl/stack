from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, circ, front, rod_y, seg, slab, squircle

DESCRIPTION = "A new key hangs on a wall key rack beside two older keys, a plus badge marking the one just cut."


def key(s, x, z, ink=EDGE, y=6):
    at = front(x, y, z)
    bow = [(9*cos(radians(a)), 9*sin(radians(a)) - 9) for a in range(-60, 241, 15)]
    blade = [(-3, -17), (-3, -44), (0, -47), (3, -44), (3, -40), (6, -40), (6, -36), (3, -36), (3, -32), (7, -32),
             (7, -28), (3, -28), (3, -17)]
    slab(s, at, bow + blade, 1.4, ink)
    circ(s, at, 0, -5, 2.4, ink)
    seg(s, at, [(0, -20), (0, -40)], DETAIL)


def draw(s):
    slab(s, front(0, 0, 0), squircle(100, 30, 4), 4)
    for k, x in enumerate((20, 50, 80)):
        rod_y(s, 0, 7, x, 15, 1.6)
        s.line([(x, 6, 15), (x, 6, 7)], EDGE)
        key(s, x, 8, BOLD if k == 2 else EDGE)
    badge(s, "plus", 98, 10, -14, 10)
