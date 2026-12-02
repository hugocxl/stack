from scenes.redraws._s4 import *

DESCRIPTION = "A phone on its dock shows a vertical picture framed by four bold crop corners."


def draw(s):
    s.box(-8, -14, 0, 64, 34, 8, 6)
    scr = phone(s, 0, 0, 8, 50, 98, 6)
    photo(s, scr, 3, 12, 38, 68, EDGE)
    for u, v, du, dv in ((8, 20, 1, 1), (36, 20, -1, 1), (36, 72, -1, -1), (8, 72, 1, -1)):
        path(s, scr, [(u, v + dv*10), (u, v), (u + du*10, v)], BOLD)
