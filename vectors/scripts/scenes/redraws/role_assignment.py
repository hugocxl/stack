from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, front, line, plate, rows, rrect
from scenes.redraws._s7 import glyph_on

DESCRIPTION = "An ID badge stands in a desk holder with a photo frame and name rows, a star-marked role tag clipped to its top edge."


def draw(s):
    s.box(-6, -10, 0, 82, 26, 8, 4)
    s.box(0, -2, 8, 70, 8, 3, 1.5, DETAIL)
    card = front(2, 3, 9)
    plate(s, card, 0, 0, 66, 90, 2.4, 5)
    rrect(s, card, 6, 40, 24, 30, 2, EDGE)
    circle(s, card, 18, 60, 5, EDGE)
    line(s, card, [(9, 42), (11, 49), (18, 52), (25, 49), (27, 42)], EDGE)
    rows(s, card, 36, 64, (22, 16), 7, EDGE)
    rows(s, card, 6, 28, (52, 40, 46), 7)
    rrect(s, card, 24, 80, 18, 4, 2, DETAIL)
    # Role tag on a clip at the top edge.
    s.box(46, 1, 92, 10, 5, 8, 1.5)
    tag = front(40, 6, 74)
    plate(s, tag, 0, 0, 22, 22, 1.6, 3, BOLD)
    glyph_on(s, tag, "star", 11, 11, 7)
