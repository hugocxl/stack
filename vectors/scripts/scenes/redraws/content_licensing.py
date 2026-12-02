from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, rr, seg, slab, squircle, top

DESCRIPTION = "Photo slides lie in rows on a glowing lightbox, one licensed slide set apart under a lock badge."


def slide(s, x, y, z, ink=EDGE):
    at = slab(s, top(x, y, z), squircle(18, 18, 1), 1, ink)
    rr(s, at, 3.5, 4, 11, 10, .5, DETAIL)
    seg(s, at, [(3.5, 8), (7, 11), (10, 9), (14.5, 12)], DETAIL)


def draw(s):
    blk(s, 0, 0, 0, 110, 80, 8, 3)
    rr(s, top(0, 0, 8), 5, 5, 100, 70, 2, DETAIL)
    for j in range(3):
        for i in range(4):
            if (i, j) != (2, 1):
                slide(s, 10 + i*24, 9 + j*23, 9)
    slide(s, 62, 38, 20, BOLD)
    badge(s, "lock", 86, 54, 34, 10)
