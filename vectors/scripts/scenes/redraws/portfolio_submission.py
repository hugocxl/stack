from geometry import DETAIL
from scenes.redraws._s6 import badge, picture, slab

DESCRIPTION = "An artist's portfolio case lies flat with a drawing sliding out of its open side, beside an upload badge."


def draw(s):
    slab(s, 0, 0, 0, 100, 76, 3, 4)
    d = slab(s, 56, 6, 3, 84, 64, .8)
    picture(d, 48, 8, 32, 48)
    case = slab(s, 0, 0, 3.8, 100, 76, 5, 4)
    case.line([(4, 72), (96, 72)], DETAIL, dashed=True)
    case.raise_(30, 34, 14, 3, 2, 1.5)
    badge(s, "up", 30, 96, 14, 13)
