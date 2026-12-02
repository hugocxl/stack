from geometry import BOLD, DETAIL
from scenes.redraws._s6 import circle, sheet, stamp

DESCRIPTION = "A rubber stamp stands on a payroll sheet ruled in rows, beside the bold check it has just printed."


def draw(s):
    sheet(s, 6, -6, 0, 76, 96, .8)
    f = sheet(s, 0, 0, .8, 76, 96, .8)
    for j in range(7):
        f.line([(6, 10 + j*7), (70, 10 + j*7)], DETAIL)
    f.line([(30, 10), (30, 52)], DETAIL)
    f.line([(52, 10), (52, 52)], DETAIL)
    f.loop([(24 + a, 74 + b) for a, b in circle(10)], BOLD)
    f.glyph("check", 24, 74, 7, BOLD)
    stamp(s, 44, 58, 1.6, 26, 20)
