from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, desk, laptop, turned

DESCRIPTION = "A first desk is set up with an open laptop, a desk lamp and a potted plant, the laptop screen showing a bold check."


def draw(s):
    desk(s, 0, 0, 0, 140, 64, 60)
    lamp_x, lamp_y = 18, 14
    s.disk(lamp_x, lamp_y, 60, 9, 9, 2.4)
    s.tube([(lamp_x, lamp_y, 62), (lamp_x + 6, lamp_y, 92), (lamp_x + 22, lamp_y, 98)], 1.3, EDGE)
    turned(s, [(1.5, 0), (4, -2), (8, -9), (9, -11)], lamp_x + 24, lamp_y, 100)
    scr = laptop(s, 40, 8, 60, 64, 40, 40, 12)
    scr.glyph("check", 28, 16, 9, BOLD)
    turned(s, [(7, 0), (8.5, 12), (9, 12.5)], 120, 30, 60)
    for a, b, c in ((-5, 0, 26), (5, 2, 30), (0, -4, 32), (2, 5, 24)):
        s.line([(120, 30, 72), (120 + a, 30 + b, 60 + c)], EDGE)
        s.disk(120 + a, 30 + b, 60 + c, 3.2, 3.2, .6)
