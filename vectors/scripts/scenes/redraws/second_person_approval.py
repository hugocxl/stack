from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, line, rrect
from scenes.redraws._s7 import clipboard

DESCRIPTION = "An approval clipboard holds two signer rows with portrait frames, the first signed and the second line taking a bold signature beside a check badge."


def draw(s):
    sheet = clipboard(s)
    line(s, sheet, [(8, 80), (40, 80)], EDGE)
    for i, v in enumerate((58, 26)):
        rrect(s, sheet, 8, v - 4, 16, 18, 2, EDGE)
        circle(s, sheet, 16, v + 8, 3, DETAIL)
        line(s, sheet, [(11, v - 2), (16, v + 3), (21, v - 2)], DETAIL)
        line(s, sheet, [(30, v - 2), (64, v - 2)], DETAIL)
        ink = EDGE if i == 0 else BOLD
        line(s, sheet, [(32, v), (36, v + 6), (40, v + 1), (44, v + 7), (48, v + 2), (54, v + 5)], ink)
    p = sheet.at(66, 26)
    badge(s, "check", p[0], p[1] + 4, p[2] + 12, 11)
