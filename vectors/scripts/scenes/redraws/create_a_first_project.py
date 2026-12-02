from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, leg, pencil, rbox, seg, slab, squircle, tilt

DESCRIPTION = "A drafting table holds a fresh blank sheet under its parallel rule, with a pencil ready and a plus badge."


def draw(s):
    for x, y in ((4, 4), (96, 4), (4, 60), (96, 60)):
        leg(s, x, y, 0, 40 + (60 - y)*.25, 1.8)
    blk(s, 2, 30, 14, 96, 4, 3, 1)
    top_ = tilt(0, 68, 40, 18)
    slab(s, top_, squircle(100, 70, 2), 3)
    slab(s, lambda u, v: top_(12 + u, 12 + v), squircle(70, 46, .5), .4)
    rbox(s, top_(2, 6), (96, 0, 0), (0, -4*.95, 4*.31), (0, .31*2, .95*2), BOLD)
    seg(s, top_, [(12, 64), (82, 64)], DETAIL)
    a, b = top_(60, 30), top_(86, 46)
    pencil(s, (a[0], a[1], a[2] + 1), (b[0], b[1], b[2] + 1), 1.6)
    badge(s, "plus", 96, 72, 56, 10)
