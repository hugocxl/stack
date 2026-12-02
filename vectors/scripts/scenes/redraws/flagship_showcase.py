from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, oval, rrect, seg, turned

DESCRIPTION = "A glass vitrine on a plinth shows one product on a turntable, its frame edges catching light."


def draw(s):
    s.box(0, 0, 0, 76, 76, 54, 2)
    s.box(-3, -3, 54, 82, 82, 4, 1.5)
    f = fy(0, 76, 0)
    rrect(s, f, 6, 6, 64, 42, 1.5, DETAIL)
    # Glass case: only the frame posts and edges, the glass is open.
    for x, y in ((2, 2), (70, 2), (2, 70)):
        s.box(x, y, 58, 4, 4, 66, .5)
    s.disk(38, 38, 58, 22, 22, 4)
    s.line([(38 + a, 38 + b, 62) for a, b in oval(0, 0, 16, 16, count=60)], DETAIL)
    turned(s, [(.1, 0), (10, 0), (12, 4), (12, 18), (9, 26), (4, 30), (4, 36), (.1, 36)], 38, 38, 62, ink=BOLD)
    s.box(-1, -1, 124, 78, 78, 4, 1.5)
    s.box(70, 70, 58, 4, 4, 66, .5)
    for z in (100, 90):
        s.line([(10, 76, z), (24, 76, z - 14)], GUIDE)
