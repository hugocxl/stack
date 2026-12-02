from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rr, seg, slab, squircle

DESCRIPTION = "A park rules board on two posts lists four guidelines, each beside its own pictogram, one row in bold."


def draw(s):
    for x in (0, 92):
        blk(s, x, 0, 0, 5, 5, 96, .8)
    board = front(-4, 6, 34)
    slab(s, board, squircle(108, 64, 2), 3)
    rr(s, board, 4, 4, 100, 56, 1, DETAIL)
    blk(s, -8, -2, 98, 116, 12, 3, 1)
    s.face([(-8, 10, 98), (108, 10, 98), (108, 4, 106), (-8, 4, 106)], EDGE)
    for k, v in enumerate((46, 35, 24, 13)):
        ink = BOLD if k == 1 else EDGE
        circ(s, board, 14, v, 4.5, ink)
        if k == 0:
            seg(s, board, [(11, v - 2), (14, v + 2), (17, v - 2)], ink)
        elif k == 1:
            seg(s, board, [(11, v - 2), (14, v - 2), (17, v + 1)], ink)
        elif k == 2:
            seg(s, board, [(11, v + 3), (17, v - 3)], ink)
        else:
            circ(s, board, 14, v, 1.5, ink)
        seg(s, board, [(24, v + 1.5), (24 + (60, 48, 66, 40)[k], v + 1.5)], ink)
        seg(s, board, [(24, v - 2.5), (24 + (40, 52, 30, 46)[k], v - 2.5)], DETAIL)
