from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line, rows
from scenes.redraws._s7 import clipboard

DESCRIPTION = "A catering clipboard holds a sample menu with a place-setting header and three course rows, the main course in bold."


def draw(s):
    sheet = clipboard(s)
    circle(s, sheet, 34, 72, 7, EDGE)
    circle(s, sheet, 34, 72, 4, DETAIL)
    line(s, sheet, [(22, 66), (22, 78)], EDGE)
    line(s, sheet, [(46, 66), (46, 78)], EDGE)
    for i, v in enumerate((54, 38, 22)):
        ink = BOLD if i == 1 else EDGE
        line(s, sheet, [(8, v), (8 + (34, 44, 30)[i], v)], ink)
        line(s, sheet, [(8, v - 5), (40, v - 5)], DETAIL)
        line(s, sheet, [(56, v), (62, v)], DETAIL)
