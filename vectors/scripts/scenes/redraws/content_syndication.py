from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, front, lines, rr, seg, slab, squircle, tilt

DESCRIPTION = "A news rack shows the same front page in three pockets, the source copy in bold and its syndicated copies beside it."


def draw(s):
    blk(s, 0, 0, 0, 108, 30, 6, 1.5)
    blk(s, 0, 0, 6, 108, 6, 70, 1)
    for k in range(3):
        x = 4 + k*34
        ink = BOLD if k == 0 else EDGE
        at = tilt(x + 2, 22, 6, 72)
        page = slab(s, at, squircle(28, 44, .5), 1.2, ink)
        seg(s, page, [(3, 38), (25, 38)], ink)
        rr(s, page, 3, 20, 13, 13, .5, DETAIL)
        lines(s, page, 18, 32, (7, 7, 6), 4, DETAIL)
        lines(s, page, 3, 15, (22, 18, 22), 4, DETAIL)
        s.face([(x, 26, 6), (x + 32, 26, 6), (x + 32, 26, 22), (x, 26, 22)], EDGE)
        s.face([(x + 32, 18, 6), (x + 32, 26, 6), (x + 32, 26, 22), (x + 32, 18, 22)], EDGE)
