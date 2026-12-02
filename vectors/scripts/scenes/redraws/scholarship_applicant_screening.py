from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line, rrect
from scenes.redraws._s7 import clipboard, magnifier_flat

DESCRIPTION = "A magnifier lies across the applicant rows of a scholarship application on a clipboard under its mortarboard letterhead."


def draw(s):
    sheet = clipboard(s)
    line(s, sheet, [(26, 80), (34, 84), (42, 80), (34, 76), (26, 80)], EDGE)
    line(s, sheet, [(30, 78), (30, 74), (38, 74), (38, 78)], EDGE)
    line(s, sheet, [(14, 68), (54, 68)], DETAIL)
    for i, v in enumerate((56, 44, 32, 20)):
        circle(s, sheet, 11, v, 2.5, BOLD if i == 1 else DETAIL)
        line(s, sheet, [(18, v), (18 + (36, 28, 40, 24)[i], v)], BOLD if i == 1 else DETAIL)
    magnifier_flat(s, sheet, 40, 44, 13, handle=(1, -1), length=26)
