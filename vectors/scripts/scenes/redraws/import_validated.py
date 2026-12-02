from scenes.redraws._s4 import *

DESCRIPTION = "A sheet-fed scanner has moved its whole stack into the output ledge, the top sheet stamped with a check."


def draw(s):
    _, out = scanner(s, inp=0, out=4, out_ink=BOLD)
    lines(s, out, 8, 20, [30, 22], 5)
    mark(s, out, "check", 60, 14, 8, BOLD)
