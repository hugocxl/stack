from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rr, seg

DESCRIPTION = "One lever-arch policy binder is pulled forward from a shelf row, its spine label marked with a check."


def binder(s, x, y, ink=EDGE, check=False):
    blk(s, x, y, 4, 18, 30, 62, 1.5, ink)
    sp = front(x, y + 30, 4)
    rr(s, sp, 3, 32, 12, 22, 1, ink if check else DETAIL)
    circ(s, sp, 9, 14, 3.4, EDGE)
    seg(s, sp, [(4, 4), (14, 4)])
    if check:
        seg(s, sp, [(5, 43), (8, 39), (13, 48)], BOLD)
    else:
        seg(s, sp, [(5, 46), (13, 46)])
        seg(s, sp, [(5, 41), (11, 41)])


def draw(s):
    blk(s, -6, -6, -2, 98, 6, 72, 1)
    blk(s, -6, -2, 0, 98, 38, 4, 1)
    binder(s, 0, 2)
    binder(s, 20, 16, BOLD, check=True)
    binder(s, 40, 2)
    binder(s, 60, 2)
