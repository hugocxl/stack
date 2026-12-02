from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, circ, cyl, rr, seg, slab, top

DESCRIPTION = "A film reel unspools a strip across the table, one frame of the strip marked with a star badge."


def draw(s):
    cyl(s, 0, 0, 0, 34, 2)
    cyl(s, 0, 0, 10, 34, 2)
    s.disk(0, 0, 2, 26, 26, 8)
    hub = top(0, 0, 12)
    circ(s, hub, 0, 0, 5, EDGE)
    for a in range(0, 360, 60):
        u, v = 18*cos(radians(a)), 18*sin(radians(a))
        circ(s, hub, u, v, 6, DETAIL)
    strip = top(10, 24, .6)
    slab(s, strip, [(0, 0), (110, 0), (110, 22), (0, 22)], .6)
    for k in range(5):
        u = 6 + k*21
        rr(s, strip, u, 5, 17, 12, 1, BOLD if k == 3 else DETAIL)
        for v in (2, 19.5):
            for d in (2, 8, 14):
                rr(s, strip, u + d - 1, v - .7, 2.4, 1.4, .4, DETAIL)
    seg(s, top(10, 24, 1.2), [(70, 14), (76, 8), (82, 12), (88, 6)], BOLD)
    badge(s, "star", 92, 40, 16, 10)
