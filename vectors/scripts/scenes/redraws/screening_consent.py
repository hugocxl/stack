from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rrect
from scenes.redraws._s7 import clipboard

DESCRIPTION = "A clinic clipboard holds a screening form with a medical cross header, short check rows and a bold signed consent line."


def draw(s):
    sheet = clipboard(s)
    for a, b in (((30, 76), (30, 82)), ((27, 79), (33, 79))):
        pass
    line(s, sheet, [(14, 66), (14, 82)], EDGE)
    line(s, sheet, [(6, 74), (22, 74)], EDGE)
    line(s, sheet, [(30, 78), (60, 78)], EDGE)
    line(s, sheet, [(30, 72), (50, 72)], DETAIL)
    for i, v in enumerate((56, 46, 36)):
        rrect(s, sheet, 8, v - 3, 6, 6, 1, EDGE)
        if i < 2:
            line(s, sheet, [(9, v), (10.5, v - 1.5), (13, v + 2)], EDGE)
        line(s, sheet, [(18, v), (18 + (30, 24, 34)[i], v)], DETAIL)
    line(s, sheet, [(8, 14), (60, 14)], DETAIL)
    line(s, sheet, [(10, 16), (16, 24), (20, 17), (25, 23), (30, 18), (38, 21)], BOLD)
