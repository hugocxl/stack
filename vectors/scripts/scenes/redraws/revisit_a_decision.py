from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import ground, line, rows, rrect

DESCRIPTION = "A cube pad of square notes shows a checked decision box on its top sheet, with a history badge beside it."


def draw(s):
    s.box(0, 0, 0, 70, 70, 34, 1.5)
    for z in range(4, 34, 4):
        s.line([(0, 70, z), (70, 70, z), (70, 0, z)], DETAIL)
    top = ground(0, 70, 34)
    rrect(s, top, 8, 46, 12, 12, 2, BOLD)
    line(s, top, [(10, 52), (13, 49), (18, 56)], BOLD)
    rows(s, top, 26, 55, (32, 22), 6, EDGE)
    rows(s, top, 8, 34, (52, 44, 30), 7)
    badge(s, "refresh", 82, 34, 48, 12)
