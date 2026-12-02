from math import sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s7 import ridge

DESCRIPTION = "Three ridge plates stand one behind another on a base: the original signal at the back, the bold trend in the middle and the season in front."


def draw(s):
    s.box(-6, -6, 0, 130, 74, 5, 4)
    ridge(s, 6, lambda u: 34 + u*.22 + 8*sin(u/5) + 3*sin(u/1.7), 0, 118, 4, EDGE, DETAIL, base=5)
    ridge(s, 32, lambda u: 22 + u*.22, 0, 118, 4, EDGE, BOLD, base=5)
    ridge(s, 58, lambda u: 12 + 7*sin(u/5), 0, 118, 4, EDGE, EDGE, base=5)
