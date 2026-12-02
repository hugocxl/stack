from scenes.redraws._s4 import *

DESCRIPTION = "A desk globe stands beside a small monitor previewing a page in the chosen locale."


def draw(s):
    scr = monitor(s, 40, 0, 110, 72, 5, 22)
    rect(s, scr, 4, 50, 102, 12, 2, DETAIL)
    circle(s, scr, 12, 56, 4, BOLD)
    lines(s, scr, 6, 40, [70, 50], 7, EDGE)
    lines(s, scr, 6, 24, [90, 84, 60], 6)
    globe(s, 10, 50, 0, 28)
