from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s2 import flag_pole

DESCRIPTION = "A road with a dashed centre line turns across a ground plate past three milestone posts and ends at a planted flag."


def milestone(s, x, y, ink=EDGE):
    s.box(x - 3, y - 3, 4, 6, 6, 14, 1.2, ink)
    s.box(x - 5, y - 5, 18, 10, 10, 3, 1.5, ink)


def draw(s):
    s.box(-10, -10, 0, 150, 96, 4, 5, DETAIL)
    # Road: three straight runs on the axes.
    s.box(0, 50, 4, 60, 18, 1, 1)
    s.box(42, 10, 4, 18, 58, 1, 1)
    s.box(42, 10, 4, 90, 18, 1, 1)
    for a, b in (((4, 59), (44, 59)), ((51, 58), (51, 22)), ((56, 19), (126, 19))):
        s.line([(a[0], a[1], 5.05), (b[0], b[1], 5.05)], GUIDE, True)
    milestone(s, 8, 76, BOLD)
    milestone(s, 68, 44)
    milestone(s, 100, 34)
    flag_pole(s, 136, 19, 5, 40, 18)
    s.disk(136, 19, 5, 4, 4, 2)
