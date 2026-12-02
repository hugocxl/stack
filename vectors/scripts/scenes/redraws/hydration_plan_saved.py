from scenes.redraws._s4 import *

DESCRIPTION = "A tent desk calendar has a water drop printed in each planned day and one saved day outlined, with a check badge."


def draw(s):
    at, (u0, v0, cw, ch) = calendar(s, 0, 0, 104, 80, 16, 4, 5, bold=(3, 1))
    drop(s, at, 10, 64, 3.5, EDGE)
    lines(s, at, 20, 68, [40], 5, EDGE)
    for r in range(4):
        for c in range(5):
            if (c + r) % 2 == 0 or (c, r) == (3, 1):
                drop(s, at, u0 + c*cw + cw/2, v0 - (r + 1)*ch + ch*.28, 2.4, BOLD if (c, r) == (3, 1) else DETAIL)
    badge(s, "check", 104, 2, 78, 12)
