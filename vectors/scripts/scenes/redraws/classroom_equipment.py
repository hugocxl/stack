from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, cyl, front, leg, rod_x, rr, seg, slab, squircle

DESCRIPTION = "A mobile classroom whiteboard on castored feet holds a marker and eraser on its ledge below a sketched diagram."


def draw(s):
    for x in (0, 110):
        blk(s, x - 3, -16, 4, 6, 32, 3, 1.5)
        for y in (-14, 14):
            cyl(s, x, y, 0, 2.4, 4)
        leg(s, x, 0, 7, 96, 1.8)
    board = front(2, 1, 32)
    slab(s, board, squircle(106, 62, 2), 3)
    rr(s, board, 3, 3, 100, 56, 1, DETAIL)
    for u, v in ((20, 40), (52, 22), (82, 42)):
        rr(s, board, u - 10, v - 6, 20, 12, 2, EDGE)
    seg(s, board, [(30, 40), (42, 24)], DETAIL)
    seg(s, board, [(62, 24), (72, 40)], DETAIL)
    seg(s, board, [(12, 14), (36, 14)], DETAIL)
    blk(s, 6, 1, 28, 98, 8, 2, 1)
    rod_x(s, 30, 52, 6, 32, 1.8, BOLD)
    s.box(64, 2, 30, 18, 6, 5, 1.5)
