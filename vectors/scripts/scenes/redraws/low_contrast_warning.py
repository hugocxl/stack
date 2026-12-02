from scenes.redraws._s4 import *

DESCRIPTION = "Two nearly identical colour cards stand side by side in a holder, the paler one too faint, with a warning triangle."


def draw(s):
    s.box(0, 0, 0, 160, 34, 8, 3)
    for i, x in enumerate((8, 84)):
        c = F(x, 18, 8)
        slab(s, c, squircle(68, 84, 4), 2, EDGE)
        if i == 0:
            for k in range(14):
                path(s, c, [(6 + k*4.2, 8), (6 + k*4.2, 76)], DETAIL)
            circle(s, c, 34, 42, 14, BOLD)
        else:
            for k in range(7):
                path(s, c, [(6 + k*8.4, 8), (6 + k*8.4, 76)], GUIDE)
            circle(s, c, 34, 42, 14, GUIDE)
    s.box(0, 26, 8, 160, 4, 10, 1)
    warning(s, 150, 46, 8, 40, 5)
