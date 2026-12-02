from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import panel

DESCRIPTION = "A wall-mounted access reader with a keypad shows a bold pause sign on its display."


def draw(s):
    wall = panel(s, -20, 0, 0, 110, 90, 4)
    wall.line([(0, 0), (110, 0)], DETAIL)
    body = panel(s, 18, 9, 10, 44, 70, 9, 4)
    scr = body.raise_(7, 44, 30, 18, 1.2, 2)
    scr.glyph("pause", 15, 9, 6, BOLD)
    for j in range(3):
        for i in range(3):
            body.raise_(8 + i*10, 8 + j*10, 8, 7, 1.5, 1.5, EDGE)
    body.oval(36, 60, 1.6, ink=EDGE)
