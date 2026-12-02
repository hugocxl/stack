from scenes.redraws._s4 import *

DESCRIPTION = "A wrench lies in front of a desk calendar whose service date is outlined in bold."


def draw(s):
    at, (u0, v0, cw, ch) = calendar(s, 0, 0, 120, 92, 16, 4, 6, bold=(4, 2))
    rect(s, at, 8, 78, 30, 8, 2, EDGE)
    for r in range(4):
        for c in range(6):
            if (c + 2*r) % 5 == 0:
                path(s, at, [(u0 + c*cw + 4, v0 - (r + 1)*ch + ch*.4), (u0 + c*cw + cw - 4, v0 - (r + 1)*ch + ch*.4)], DETAIL)
    wrench(s, 10, 60, 0, 100, BOLD)
