from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rr, seg, top

DESCRIPTION = "A drawing tablet shows one selected shape with corner handles, a small toolbar raised just above it, and a stylus beside."


def draw(s):
    blk(s, 0, 0, 0, 120, 84, 5, 5)
    pad = top(0, 0, 5)
    rr(s, pad, 18, 8, 96, 70, 2, DETAIL)
    for v in (16, 30, 44):
        rr(s, pad, 5, v, 8, 10, 1.5, EDGE)
    rr(s, pad, 50, 36, 26, 22, 3, EDGE)
    seg(s, pad, [(46, 32), (80, 32), (80, 62), (46, 62), (46, 32)], DETAIL, dashed=True)
    for u, v in ((46, 32), (80, 32), (80, 62), (46, 62)):
        rr(s, pad, u - 1.5, v - 1.5, 3, 3, .5, EDGE)
    blk(s, 46, 20, 9, 34, 9, 4, 2, BOLD)
    for k in range(3):
        rr(s, top(46, 20, 13), 4 + k*10, 2.5, 6, 4, 1, DETAIL)
    s.line([(63, 29, 9), (63, 32, 5)], DETAIL)
    s.tube([(100, 86, 6.5), (128, 60, 6.5)], 2.2, EDGE)
    s.line([(98, 88, 6.5), (100, 86, 6.5)], EDGE)
