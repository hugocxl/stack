from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import in_tray, tray_front

DESCRIPTION = "An earlier copy is restored to the top of a desk tray stack, a bold looping return arrow printed on its page."


def draw(s):
    top = in_tray(s, sheets=5)
    line(s, top, [(6, 74), (30, 74)], EDGE)
    rows(s, top, 6, 66, (52, 44, 50, 36), 6)
    loop = [(31 + 13*cos(radians(a)), 26 + 13*sin(radians(a))) for a in range(60, 360, 12)]
    line(s, top, loop, BOLD)
    tip = loop[-1]
    line(s, top, [(tip[0] - 5, tip[1] + 1), tip, (tip[0] - 1, tip[1] - 5)], BOLD)
    tray_front(s)
