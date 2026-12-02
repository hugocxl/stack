from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rrect
from scenes.redraws._s7 import clipboard

DESCRIPTION = "A booking checklist on a clipboard has two completed fields, and a bold curved arrow loops back to the first empty one."


def draw(s):
    sheet = clipboard(s)
    line(s, sheet, [(8, 82), (36, 82)], EDGE)
    for i, v in enumerate((66, 50, 34, 18)):
        rrect(s, sheet, 8, v - 3, 6, 6, 1, EDGE if i < 2 else (BOLD if i == 2 else DETAIL))
        if i < 2:
            line(s, sheet, [(9, v), (10.5, v - 1.5), (13, v + 2)], EDGE)
        rrect(s, sheet, 18, v - 4, 34, 8, 2, EDGE if i < 2 else (BOLD if i == 2 else DETAIL))
        if i < 2:
            line(s, sheet, [(21, v), (40, v)], DETAIL)
    from math import cos, radians, sin
    arc = [(56 + 10*cos(radians(a)), 26 + 10*sin(radians(a))) for a in range(-90, 91, 10)]
    line(s, sheet, [(48, 16)] + arc[::-1][::-1] if False else [(50, 16)] + arc + [(54, 36)], BOLD)
    line(s, sheet, [(57, 39), (53, 36), (57, 33)], BOLD)
