from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rbox, rr, seg, slab, squircle, top

DESCRIPTION = "A proof sheet comes out of a printer with a landscape and a calibration strip of swatches along its margin."


def draw(s):
    rbox(s, (14, 2, 30), (62, 0, 0), (0, -2, 0), (0, -14, 26))
    blk(s, 0, 0, 0, 90, 58, 30, 3)
    lid = top(0, 0, 30)
    seg(s, lid, [(4, 40), (86, 40)], DETAIL)
    rr(s, lid, 62, 44, 22, 10, 1.5, EDGE)
    circ(s, lid, 56, 49, 2, DETAIL)
    seg(s, top(0, 0, 12), [(10, 58), (80, 58)], EDGE)
    blk(s, 8, 58, 4, 74, 26, 2, 1.5)
    sheet = slab(s, top(14, 50, 12.6), squircle(62, 40, 1), .6)
    rr(s, sheet, 5, 4, 52, 24, 1, DETAIL)
    seg(s, sheet, [(5, 20), (18, 12), (28, 18), (40, 8), (57, 16)], DETAIL)
    circ(s, sheet, 46, 22, 3, DETAIL)
    for k in range(8):
        rr(s, sheet, 5 + k*6.6, 31, 5, 5, .6, BOLD if k == 5 else EDGE)
        for j in range(k % 4):
            seg(s, sheet, [(6 + k*6.6, 32 + j*1.2), (9.6 + k*6.6, 32 + j*1.2)])
