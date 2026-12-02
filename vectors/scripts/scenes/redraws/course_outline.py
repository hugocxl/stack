from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, lines, rr, seg, slab, squircle, top

DESCRIPTION = "An open ring binder holds a syllabus with lesson dividers whose tabs step down its right edge."


def draw(s):
    s.box(0, 0, 0, 64, 88, 2, 2)
    s.box(66, 0, 0, 64, 88, 2, 2)
    stack = slab(s, top(72, 4, 8), squircle(52, 80, 1), 6)
    for k, v in enumerate((14, 34, 54)):
        ink = BOLD if k == 1 else EDGE
        blk(s, 124, 4 + v, 4 + k*1.5, 8, 12, .8, .6, ink)
    lines(s, stack, 8, 70, (36, 30, 38, 24, 34, 28, 36, 20, 30, 34, 24), 6, DETAIL)
    rr(s, stack, 6, 44, 40, 8, 1, BOLD)
    for v in (18, 44, 70):
        s.tube([(70, v, 2), (68, v, 9), (64, v, 12), (60, v, 9), (60, v, 4)], 1.4, EDGE)
    lines(s, top(0, 0, 2), 10, 74, (30, 24), 6, DETAIL)
