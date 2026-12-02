from scenes.redraws._s4 import *

DESCRIPTION = "Three paint pots stand in front of a framed landscape canvas, the middle pot filled with the picture's key colour."


def draw(s):
    for x in (14, 96):
        s.box(x, -14, 0, 10, 20, 4, 2)
    f = F(0, 0, 4)
    slab(s, f, squircle(120, 84, 3), 6)
    rect(s, f, 7, 7, 106, 70, 1.5, DETAIL)
    photo(s, f, 10, 10, 100, 64, EDGE, frame=False)
    for i, x in enumerate((24, 60, 96)):
        ink = BOLD if i == 1 else EDGE
        turned(s, [(13, 0), (14, 2), (14, 22), (13, 24)], x, 40, 0, ink, steps=2)
        s.ellipse(x, 40, 24, 11, 11, DETAIL)
        hatch = {0: 3, 1: 0, 2: 5}[i]
        top = G(x, 40, 24)
        if hatch:
            for k in range(-2, 3):
                path(s, top, [(k*hatch - 6, -6), (k*hatch + 6, 6)], GUIDE)
        else:
            circle(s, top, 0, 0, 6, BOLD)
