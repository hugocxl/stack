from scenes.redraws._s4 import *

DESCRIPTION = "A stopwatch stands at the end of a short motion rail whose carriage has run from its start stop to its finish stop."


def draw(s):
    s.box(0, 0, 0, 150, 20, 6, 3)
    s.box(4, 7, 6, 142, 6, 3, 1)
    for x in (6, 138):
        s.box(x, 0, 6, 6, 20, 14, 1.5)
    s.box(14, 2, 9, 22, 16, 10, .5, GUIDE) if False else rect(s, G(14, 18, 9.2), 0, 0, 22, 16, 2, GUIDE, dashed=True)
    s.box(112, 1, 9, 24, 18, 12, 3, BOLD)
    top = G(0, 20, 6)
    for k in range(13):
        u = 14 + k*10
        path(s, F(0, 20, 0), [(u, 1.5), (u, 4.5 if k % 2 else 3)], DETAIL)
    stopwatch(s, 70, -50, 0, 26, 130)
