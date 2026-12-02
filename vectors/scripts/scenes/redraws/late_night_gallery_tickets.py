from scenes.redraws._s4 import *

DESCRIPTION = "Two die-cut gallery tickets lie overlapped, the top one printed with a framed picture and a crescent moon."


def draw(s):
    t0 = ticket(s, G(20, 40, 0), 130, 60, 1.5)
    lines(s, t0, 10, 40, [40], 6)
    t = ticket(s, G(0, 90, 1.5), 130, 60, 1.5, ink=BOLD)
    rect(s, t, 10, 12, 44, 36, 1.5, EDGE)
    rect(s, t, 14, 16, 36, 28, 1, DETAIL)
    photo(s, t, 14, 16, 36, 28, GUIDE, frame=False)
    lines(s, t, 60, 42, [26, 18], 7)
    moon = [*arc(110, 30, 12, 60, 300, 20), *arc(116, 30, 9, 240, 120, 16)]
    loop(s, t, moon, BOLD)
