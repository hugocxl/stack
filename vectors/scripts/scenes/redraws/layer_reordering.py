from scenes.redraws._s4 import *

DESCRIPTION = "Three design layers float in an exploded stack, the bottom one lifting past the others to the top."


def draw(s):
    W, D = 120, 90
    for i, z in enumerate((0, 30, 60)):
        s.box(0, 0, z, W, D, 4, 6, EDGE)
        t = G(0, D, z + 4)
        if i == 0:
            rect(s, t, 10, 10, 100, 70, 3, GUIDE, dashed=True)
        elif i == 1:
            photo(s, t, 14, 14, 60, 40, DETAIL)
        else:
            lines(s, t, 14, 70, [60, 40], 8, DETAIL)
    for u, v in ((0, 0), (W, 0), (W, D)):
        s.line([(u, v, 6), (u, v, 90)], GUIDE, dashed=True)
    s.box(10, -6, 96, W, D, 4, 6, BOLD)
    t = G(10, D - 6, 100)
    circle(s, t, 40, 40, 18, EDGE)
    rect(s, t, 66, 24, 36, 34, 3, EDGE)
    arrow2d(s, R(W + 14, D, 0), [(D/2, 30), (D/2, 96)], BOLD, 7)
