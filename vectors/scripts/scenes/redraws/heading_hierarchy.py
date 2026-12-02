from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg

DESCRIPTION = "Three nesting wooden crates of decreasing size sit stacked, the largest at the base and its lid label bold."


def crate(s, x, y, z, w, d, h, ink=EDGE):
    s.box(x, y, z, w, d, h, 1, ink=ink)
    f = fy(x, y + d, z)
    for v in (h*.33, h*.66):
        seg(s, f, (2, v), (w - 2, v))
    side = lambda u, v: (x + w, y + d - u, z + v)
    for v in (h*.33, h*.66):
        s.line([side(2, v), side(d - 2, v)], DETAIL)
    rrect(s, f, w/2 - w*.18, h*.4, w*.36, h*.2, .8, ink if ink == BOLD else DETAIL)


def draw(s):
    crate(s, 0, 0, 0, 110, 70, 30, BOLD)
    crate(s, 14, 10, 30, 80, 50, 24)
    crate(s, 28, 20, 54, 50, 32, 18)
