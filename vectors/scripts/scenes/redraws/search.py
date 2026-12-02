from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line, rows, rrect
from scenes.redraws._s7 import monitor

DESCRIPTION = "A desktop monitor shows a large search field with a bold magnifier icon and a typed query above faint result rows."


def draw(s):
    screen = monitor(s, 116, 78)
    for k in range(3):
        circle(s, screen, 5 + k*4, 64, 1, DETAIL)
    rrect(s, screen, 10, 38, 88, 16, 8, EDGE)
    circle(s, screen, 21, 46, 4, BOLD)
    line(s, screen, [(24, 43), (28, 39)], BOLD)
    line(s, screen, [(32, 46), (58, 46)], EDGE)
    line(s, screen, [(60, 41), (60, 51)], BOLD)
    rows(s, screen, 12, 26, (70, 56, 64), 7)
