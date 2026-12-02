from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import drum, ground, rows

DESCRIPTION = "A data record slides out of a stacked database drum along a ground arrow pointing away from it."


def draw(s):
    drum(s, 0, 0, 0, 26, 16)
    arrow(s, [(30, 0, 0), (60, 0, 0)], BOLD, head=8)
    s.box(80, -14, 0, 36, 28, 4, 2)
    s.box(80, -14, 4, 36, 28, 4, 2)
    rows(s, ground(80, 14, 8), 6, 20, (22, 16, 19), 5)
