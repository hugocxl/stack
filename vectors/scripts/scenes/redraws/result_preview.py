from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, ground, line, rrect
from scenes.redraws._s7 import lightbox

DESCRIPTION = "Mounted slides lie on a lightbox, and a loupe stands on the image corner of the one picked result."


def slide(s, x, y, ink=EDGE):
    s.box(x, y, 9, 30, 30, 1.6, 2, ink)
    t = ground(x, y + 30, 10.6)
    rrect(s, t, 5, 6, 20, 18, 1, DETAIL)
    return t


def draw(s):
    lightbox(s, 120, 90)
    for x, y in ((8, 10), (44, 10), (80, 10), (8, 50)):
        t = slide(s, x, y)
        line(s, t, [(7, 9), (12, 16), (16, 12), (22, 20)], DETAIL)
    t = slide(s, 44, 50, BOLD)
    line(s, t, [(7, 9), (12, 18), (16, 13), (22, 21)], EDGE)
    circle(s, t, 18, 19, 2, EDGE)
    s.disk(66, 58, 10.6, 13, 13, 22, EDGE)
    s.disk(66, 58, 32.6, 15, 15, 4, BOLD)
    s.ellipse(66, 58, 36.6, 10, 10, EDGE)
    s.line([(66 + 13, 58, 14), (66 + 13, 58, 30)], DETAIL)
