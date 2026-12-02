from scenes.redraws._s4 import *

DESCRIPTION = "A lidded course box with a mortarboard on its lid is shut by a padlock through its front hasp."


def draw(s):
    s.box(0, 0, 0, 130, 90, 50, 3)
    s.box(-2, -2, 50, 134, 94, 14, 3)
    top = G(-2, 92, 64)
    loop(s, top, [(40, 46), (67, 60), (94, 46), (67, 32)], EDGE)
    path(s, top, [(52, 40), (52, 30), (82, 30), (82, 40)], DETAIL)
    f = F(0, 90, 0)
    for k in range(4):
        path(s, f, [(8, 10 + k*8), (60, 10 + k*8)], GUIDE)
    s.box(55, 92, 40, 20, 3, 22, 1)
    padlock(s, 49, 104, 12, 32, 26, 9, ink=BOLD)
