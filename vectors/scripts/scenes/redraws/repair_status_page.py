from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, front, line, plate, rrect
from scenes.redraws._s7 import glyph_on

DESCRIPTION = "A repair tag with a wrench emblem and a three-of-five segmented progress strip hangs by its string from the handle of a toolbox."


def draw(s):
    s.box(0, 0, 0, 100, 44, 30, 3)
    s.box(-2, -2, 30, 104, 48, 6, 3)
    for x in (24, 76):
        s.box(x - 3, 18, 36, 6, 8, 12, 1)
    s.tube([(21, 22, 48), (79, 22, 48)], 2.4)
    f = front(0, 44, 0)
    rrect(s, f, 40, 18, 20, 8, 2, EDGE)
    for x in (8, 92):
        line(s, f, [(x, 4), (x, 26)], DETAIL)
    # String and tag.
    s.line([(60, 22, 46), (60, 50, 38), (60, 54, 28)], DETAIL)
    tag = front(40, 54, -6)
    outline = [(0, 0), (40, 0), (40, 28), (24, 34), (16, 34), (0, 28)]
    from scenes.redraws._s2 import slab
    slab(s, tag, outline, 1.2, EDGE)
    circle(s, tag, 20, 29, 2, EDGE)
    for k in range(5):
        rrect(s, tag, 4 + k*6.6, 5, 5.2, 5, 1, BOLD if k < 3 else DETAIL)
    from scenes.redraws._kit import _strokes
    line(s, tag, [(14, 20), (26, 14)], EDGE)
    circle(s, tag, 12, 21, 3, EDGE)
    circle(s, tag, 28, 13, 3, EDGE)
