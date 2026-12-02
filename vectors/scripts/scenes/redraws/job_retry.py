from scenes.redraws._s4 import *

DESCRIPTION = "A parcel rides back onto the start of a short belt conveyor along a return loop, with a refresh badge."


def draw(s):
    h = conveyor(s, 0, 0, 170, 50, 30)
    s.box(30, 10, h, 34, 30, 26, 2, BOLD)
    top = G(30, 40, h + 26)
    path(s, top, [(17, 0), (17, 30)], DETAIL)
    rect(s, F(30, 40, h), 4, 12, 14, 8, 1, DETAIL)
    s.box(110, 10, h, 34, 30, 26, 2, GUIDE)
    g = G(0, 0, 0)
    arrow2d(s, g, [(160, -66), (160, -84), (10, -84), (10, -66)], EDGE, 7)
    badge(s, "refresh", 186, 52, 30, 13)
