from math import sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s7 import ridge

DESCRIPTION = "A diorama box holds a near hill cut-out and a faint far ridge pinned together by one rod, so the layers cannot slide apart, with a slash badge."


def draw(s):
    s.box(0, 0, 0, 120, 70, 5, 3)
    s.face([(0, 0, 5), (120, 0, 5), (120, 0, 70), (0, 0, 70)], DETAIL)
    ridge(s, 14, lambda u: 38 + 12*sin(u/9) + 8*sin(u/23), 4, 116, 3, DETAIL, DETAIL, base=5, dashed=True)
    ridge(s, 46, lambda u: 22 + 10*sin(u/14 + 1), 4, 116, 4, EDGE, BOLD, base=5)
    s.tube([(100, 14, 18), (100, 52, 18)], 1.4)
    s.box(120, 0, 0, 3, 70, 70, 1)
    badge(s, "slash", 108, 2, 84, 12)
