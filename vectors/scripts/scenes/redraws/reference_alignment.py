from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s2 import circle, ground, line, sheet
from scenes.redraws._s7 import lightbox

DESCRIPTION = "On a glowing lightbox a sailboat drawing is traced in bold over a nearly superimposed dashed reference, with three registration targets on the sheet."


def boat(s, p, du, dv, ink, dashed=False):
    pts = lambda q: [(u + du, v + dv) for u, v in q]
    line(s, p, pts([(20, 16), (70, 16), (62, 8), (28, 8), (20, 16)]), ink, dashed)
    line(s, p, pts([(44, 18), (44, 62), (24, 22), (44, 22)]), ink, dashed)
    line(s, p, pts([(48, 22), (48, 56), (66, 22), (48, 22)]), ink, dashed)


def draw(s):
    lightbox(s, 120, 100)
    sheet(s, ground(12, 92, 9), 96, 84, .8, 0)
    p = ground(12, 92, 9.8)
    boat(s, p, 4, 6, GUIDE, True)
    boat(s, p, 2, 5, BOLD)
    for u, v in ((8, 76), (88, 76), (8, 8)):
        circle(s, p, u, v, 4, EDGE)
        line(s, p, [(u - 6, v), (u + 6, v)], EDGE)
        line(s, p, [(u, v - 6), (u, v + 6)], EDGE)
