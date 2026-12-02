from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A row of photo prints hangs from clips on a wire, with a small review flag clipped onto one print."


def draw(s):
    for x in (-4, 168):
        s.box(x, -2, 0, 4, 4, 78, .8)
    s.tube([(0, 0, 72), (168, 0, 72)], .8)
    for k in range(4):
        x = 6 + k*41
        at = left_face(x, 0, 30)
        panel(s, at, 36, 36, .6, .8)
        rrect(s, at, 3, 9, 30, 24, .6, DETAIL)
        s.line([at(5, 11), at(14, 22), at(20, 16), at(25, 22), at(31, 11)], DETAIL)
        s.box(x + 15, -1, 64, 6, 3, 10, .6)
    # The flag clips onto the third print.
    x = 6 + 2*41 + 30
    s.box(x - 2, .5, 60, 5, 3, 8, .6, ink=BOLD)
    s.line([(x, 2, 68), (x, 2, 90)], BOLD)
    flag = left_face(x, 2, 78)
    panel(s, flag, 16, 12, .6, .5, BOLD)
