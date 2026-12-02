from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import desk_pad, line, rows
from math import cos, radians, sin

DESCRIPTION = "A resume arrow curls down to the caret at the end of the last line on a spiral desk pad."


def draw(s):
    page = desk_pad(s)
    line(s, page, [(10, 78), (46, 78)], EDGE)
    rows(s, page, 10, 66, (64, 58, 30, 22, 30), 9)
    line(s, page, [(42, 33), (42, 27)], EDGE)
    arc = [(50 + 8*cos(radians(a)), 41 + 8*sin(radians(a))) for a in range(-40, 181, 10)]
    line(s, page, arc + [(42, 35)], BOLD)
    line(s, page, [(38.5, 38.5), (42, 35), (45.5, 38.5)], BOLD)
