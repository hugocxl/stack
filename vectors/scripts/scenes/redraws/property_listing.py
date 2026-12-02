from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, panel

DESCRIPTION = "A real-estate yard sign hangs from the arm of its post, a house printed on it and a bold listing rider on top."


def draw(s):
    block(s, 0, 0, 0, 6, 6, 120)
    block(s, 6, 0, 108, 80, 6, 5)
    for x in (24, 68):
        s.line([(x, 3, 108), (x, 3, 100)], EDGE)
    f = panel(s, 14, 4.5, 50, 64, 50, 2.4, 2)
    f.line([(14, 18), (14, 30), (32, 42), (50, 30), (50, 18), (14, 18)], EDGE)
    f.line([(28, 18), (28, 27), (36, 27), (36, 18)], DETAIL)
    f.rows(12, 10, (40,), 5)
    r = panel(s, 18, 4.5, 116, 56, 12, 2, 1, BOLD)
    r.line([(8, 6), (48, 6)], BOLD)
