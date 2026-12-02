from scenes.redraws._kit import arrow
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, draw_on, loop, portrait, rounded, xy

DESCRIPTION = "A content tile sits in a dashed bounding frame on a layout mat, a corner grip dragged out along a diagonal resize arrow."


def draw(s):
    s.box(-6, -6, 0, 122, 92, 4, 5)
    s.line([(0, 0, 4.2), (108, 0, 4.2), (108, 80, 4.2), (0, 80, 4.2), (0, 0, 4.2)], GUIDE, dashed=True)
    s.box(4, 4, 4, 70, 52, 6, 3)
    top = xy(4, 4, 10)
    portrait(s, top, 14, 14, 9)
    for k, length in enumerate((34, 28, 36)):
        draw_on(s, top, [(28, 8 + 7*k), (28 + length, 8 + 7*k)], EDGE if k == 0 else DETAIL)
    draw_on(s, top, loop(rounded(8, 32, 56, 14, 2)), DETAIL)
    arrow(s, [(78, 58, 4.6), (100, 74, 4.6)], BOLD, 9)
    s.box(101, 73, 4, 14, 14, 8, 3, BOLD)
