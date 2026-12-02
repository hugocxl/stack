from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, seg

DESCRIPTION = "A stepped reference gauge block has a submitted test piece pushed against its steps to check each height."


def draw(s):
    steps = [40, 32, 24, 16, 8]
    for k, h in enumerate(steps):
        x = k*18
        s.box(x, 0, 0, 18, 40, h, .8)
        f = fy(x, 40, 0)
        for v in range(2, int(h) - 1, 4):
            seg(s, f, (2, v), (6 if v % 8 else 9, v))
    # The piece: its own stepped profile slid against the gauge from the front.
    for k, h in enumerate((44, 34, 24, 17, 9)):
        ink = BOLD if k == 1 else EDGE
        s.box(k*18, 44, 0, 18, 20, h, .8, ink=ink)
