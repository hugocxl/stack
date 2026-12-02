from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import phone_dock

DESCRIPTION = "A docked smartphone shows a bold leftward reading arrow above a right-aligned heading and paragraph."


def draw(s):
    screen = phone_dock(s)
    line(s, screen, [(32, 64), (8, 64)], BOLD)
    line(s, screen, [(12, 68), (8, 64), (12, 60)], BOLD)
    line(s, screen, [(12, 50), (34, 50)], EDGE)
    for i, w in enumerate((30, 24, 28, 18, 26)):
        line(s, screen, [(34 - w, 40 - i*6), (34, 40 - i*6)], DETAIL)
