from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rod_y, rr, seg, slab, squircle

DESCRIPTION = "A plug-in timer in a wall socket leases power to a cord plugged into it, its dial pins set for a limited span."


def draw(s):
    slab(s, front(-20, 0, -30), [(0, 0), (100, 0), (100, 110), (0, 110)], 4)
    slab(s, front(4, .1, 6), squircle(52, 52, 4), 1.2)
    blk(s, 8, 1.3, 10, 44, 22, 44, 6)
    rod_y(s, 23.3, 25.5, 30, 40, 13)
    face = front(30, 25.6, 40)
    for a in range(0, 360, 15):
        on = 30 <= a <= 120
        r0, r1 = 10, 13 + (2 if on else 0)
        seg(s, face, [(r0*cos(radians(a)), r0*sin(radians(a))), (r1*cos(radians(a)), r1*sin(radians(a)))], BOLD if on else DETAIL)
    circ(s, face, 0, 0, 7, EDGE)
    seg(s, face, [(0, 0), (0, 6)], EDGE)
    rr(s, front(8, 23.3, 10), 12, 6, 20, 12, 3, DETAIL)
    blk(s, 20, 23.3, 14, 20, 10, 12, 3)
    s.tube([(30, 33.3, 18), (30, 44, 14), (30, 58, 0), (30, 72, -28)], 2, EDGE)
