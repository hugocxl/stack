from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import hcyl, sheet

DESCRIPTION = "A highlighter lies on a page where long tangled sentences give way to one short line marked in bold."


def draw(s):
    f = sheet(s, 0, 0, 0, 80, 100, 1, fold=12)
    f.rows(8, 84, (60, 62, 56, 64, 40), 5)
    for j in range(5):
        f.line([(8, 84 - j*5), (8 + (60, 62, 56, 64, 40)[j], 84 - j*5)], DETAIL)
    f.box(6, 52, 46, 8, 1, BOLD)
    f.line([(10, 56), (44, 56)], BOLD)
    f.rows(8, 38, (50, 54, 30), 6)
    hcyl(s, 46, 62, 5, 4.5, 34, "x")
    hcyl(s, 80, 62, 5, 4.6, 12, "x")
    s.line([(92, 62, 5), (97, 62, 3.4)], EDGE)
