from scenes.redraws._kit import warning
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "A timber trail post carries a plank sign with a mountain and switchback route, and a warning triangle hangs from a bracket below it."


def draw(s):
    s.box(-8, -8, 0, 16, 16, 130, .5)
    for z in (20, 40, 60, 80, 100, 120):
        front(s, -8, 8, 0).line([(2, z), (14, z - 3)], GUIDE)
    s.box(-12, -12, 130, 24, 24, 4, 1)
    sign = front(s, -50, 9, 76)
    sign.plate([(0, 0), (100, 0), (100, 46), (0, 46)], 5)
    for v in (15, 31):
        sign.line([(0, v), (100, v)], GUIDE)
    sign.line([(10, 6), (36, 38), (50, 24), (62, 34), (90, 6)], EDGE)
    sign.line([(30, 8), (44, 14), (34, 20), (50, 26)], BOLD)
    for x in (6, 94):
        sign.circle(x, 40, 1.4, DETAIL)
        sign.circle(x, 6, 1.4, DETAIL)
    rod(s, (0, 9, 60), (0, 20, 60), 1.4)
    warning(s, 0, 22, 30, 30)
