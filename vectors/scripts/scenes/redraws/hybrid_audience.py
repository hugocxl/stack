from scenes.redraws._s4 import *

DESCRIPTION = "A row of three seats faces an open laptop whose screen shows a grid of remote camera tiles, one of them live."


def draw(s):
    for i in range(3):
        chair(s, -6 + i*36, -96, 0, 30, 28, 22, 26)
    scr = laptop(s, 0, 0, 120, 74, 76, 12)
    w, h = 110, 66
    for r in range(2):
        for c in range(3):
            u, v = 4 + c*35, 6 + r*30
            ink = BOLD if (c, r) == (1, 1) else DETAIL
            rect(s, scr, u, v, 32, 26, 2, ink)
            circle(s, scr, u + 16, v + 13, 6, ink)
            circle(s, scr, u + 16, v + 13, 2.5, ink)
