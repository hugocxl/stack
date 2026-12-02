from geometry import BOLD, DETAIL
from scenes.redraws._s6 import laptop

DESCRIPTION = "Two open laptops side by side show the same document, a bold cursor editing the shared line on both."


def draw(s):
    for x, ink in ((0, DETAIL), (96, BOLD)):
        scr = laptop(s, x, 0, 0, 84, 54, 54, 14)
        for j in range(6):
            scr.line([(8, 38 - j*6), (60 - (j % 3)*10, 38 - j*6)], DETAIL)
        scr.line([(8, 20), (52, 20)], BOLD)
        scr.line([(52, 17), (52, 24)], BOLD)
        del ink
