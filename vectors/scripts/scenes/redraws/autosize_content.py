from scenes.redraws._kit import arrow
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, draw_on, loop, portrait, rounded, xy

DESCRIPTION = "A content tile sits in a dashed bounding frame on a layout mat, a corner grip dragged out along a diagonal resize arrow."


def draw(s):
    s.box(-10, -10, 0, 150, 110, 4, 6)
    s.line([(0, 0, 4.2), (128, 0, 4.2), (128, 90, 4.2), (0, 90, 4.2), (0, 0, 4.2)], GUIDE, dashed=True)
    s.box(6, 6, 4, 78, 56, 4, 3)
    top = xy(6, 6, 8)
    portrait(s, top, 14, 14, 8)
    for k, length in enumerate((40, 34, 44)):
        draw_on(s, top, [(28, 8 + 7*k), (28 + length, 8 + 7*k)], EDGE if k == 0 else DETAIL)
    draw_on(s, top, loop(rounded(8, 36, 62, 12, 2)), DETAIL)
    arrow(s, [(88, 66, 4.4), (118, 82, 4.4)], BOLD, 8)
    s.box(121, 83, 4, 12, 12, 7, 3, BOLD)
