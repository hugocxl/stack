from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, keycaps, loop, rounded, xy

DESCRIPTION = "A handheld label maker prints a name tape out of its side, a check badge where the entered name ends."


def draw(s):
    s.box(0, 0, 0, 56, 92, 14, 9)
    top = xy(0, 0, 14)
    draw_on(s, top, loop(rounded(8, 8, 40, 20, 3)), EDGE)
    draw_on(s, top, [(13, 18), (34, 18)], BOLD)
    keycaps(s, 8, 34, 14, 5, 5, 6.2, 2, 2)
    s.box(56, 10, 4, 44, 14, 1, .8)
    tape = xy(56, 10, 5)
    for u in (6, 14, 22, 30):
        draw_on(s, tape, [(u, 7), (u + 5, 7)], BOLD)
    badge(s, "check", 104, 24, 14, 9)
