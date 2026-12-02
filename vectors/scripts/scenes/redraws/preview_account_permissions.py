from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import card, portrait

DESCRIPTION = "A pair of reading glasses lies on a member profile card, previewing it through bold lenses."


def draw(s):
    c = card(s, 0, 0, 0, 110, 70, 2.6, 5)
    c.box(8, 10, 32, 42, 3, DETAIL)
    portrait(c, 24, 31, 28, EDGE)
    for j in range(3):
        c.box(48, 12 + j*14, 8, 8, 1.5, DETAIL)
        c.line([(60, 16 + j*14), (98, 16 + j*14)], DETAIL)
    for x in (40, 72):
        s.ring(x, 40, 3.2, 13, 13, 3, 1.8)
    s.tube([(53, 40, 5), (59, 40, 5)], 1, BOLD)
    s.tube([(27, 40, 5), (24, 28, 5), (24, -10, 7)], 1, EDGE)
    s.tube([(85, 40, 5), (88, 28, 5), (88, -10, 7)], 1, EDGE)
    for x in (40, 72):
        s.line([(x + 11.2*__import__("math").cos(a/57.3), 40 + 11.2*__import__("math").sin(a/57.3), 6.2) for a in range(0, 361, 10)], BOLD)
