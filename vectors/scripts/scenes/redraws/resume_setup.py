from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import line, rrect
from scenes.redraws._s7 import clipboard

DESCRIPTION = "A setup checklist on a clipboard has two completed rows, and a bold arrow on the desk points at its first open row."


def draw(s):
    sheet = clipboard(s)
    line(s, sheet, [(8, 82), (34, 82)], EDGE)
    for i, v in enumerate((66, 50, 34, 18)):
        rrect(s, sheet, 8, v - 3, 6, 6, 1, EDGE if i != 2 else BOLD)
        if i < 2:
            line(s, sheet, [(9, v), (10.5, v - 1.5), (13, v + 2)], EDGE)
        line(s, sheet, [(18, v), (18 + (36, 28, 40, 30)[i], v)], BOLD if i == 2 else DETAIL)
    p = sheet.at(0, 34)
    arrow(s, [(p[0] - 40, p[1], 0), (p[0] - 6, p[1], 0)], BOLD, head=7)
