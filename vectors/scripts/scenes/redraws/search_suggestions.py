from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line, rrect
from scenes.redraws._s7 import phone_dock

DESCRIPTION = "A docked smartphone shows a search field with three suggested query rows dropping below it, the first highlighted in bold."


def draw(s):
    screen = phone_dock(s)
    rrect(s, screen, 3, 58, 32, 9, 4.5, EDGE)
    circle(s, screen, 8, 62.5, 2, EDGE)
    line(s, screen, [(12, 62.5), (20, 62.5)], EDGE)
    for i, v in enumerate((48, 38, 28)):
        rrect(s, screen, 3, v - 4, 32, 8, 1.5, BOLD if i == 0 else DETAIL)
        circle(s, screen, 7.5, v, 1.4, EDGE if i == 0 else DETAIL)
        line(s, screen, [(11, v), (11 + (16, 12, 18)[i], v)], EDGE if i == 0 else DETAIL)
