from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rr, seg, slab, squircle

DESCRIPTION = "A fundraising thermometer sign on two posts is filled three quarters of the way to the shared goal."


def draw(s):
    for x in (0, 50):
        blk(s, x, 0, 0, 5, 5, 100, .8)
    board = front(-6, 6, 22)
    slab(s, board, squircle(66, 82, 3), 3)
    rr(s, board, 4, 4, 58, 74, 1.5, DETAIL)
    rr(s, board, 27, 22, 12, 52, 6, EDGE)
    circ(s, board, 33, 16, 10, EDGE)
    circ(s, board, 33, 16, 7, BOLD)
    rr(s, board, 30, 22, 6, 38, 3, BOLD)
    for k in range(9):
        v = 26 + k*5
        seg(s, board, [(41, v), (45 if k % 2 else 48, v)], DETAIL)
    seg(s, board, [(16, 60), (25, 60)], BOLD)
    seg(s, board, [(16, 70), (25, 70)], DETAIL)
