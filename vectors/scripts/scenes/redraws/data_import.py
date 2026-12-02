from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import drum, ground, rows

DESCRIPTION = "A data record on the ground feeds into a stacked database drum along an arrow pointing toward it."


def draw(s):
    drum(s, 0, 0, 0, 26, 16)
    arrow(s, [(0, 70, 0), (0, 32, 0)], BOLD, head=8)
    s.box(-14, 74, 0, 28, 36, 4, 2)
    s.box(-14, 74, 4, 28, 36, 4, 2)
    rows(s, ground(-14, 110, 8), 6, 28, (16, 12, 14), 5)
