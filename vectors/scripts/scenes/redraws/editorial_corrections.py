from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line, plate, rows, sheet

DESCRIPTION = "An article proof lies on a desk board with one sentence struck through and its replacement written beneath, a pencil beside it."


def draw(s):
    s.box(-8, -8, 0, 100, 120, 4, 4)
    s.box(30, 104, 4, 24, 8, 3, 1.5, DETAIL)
    page = ground(4, 104, 4)
    sheet(s, page, 76, 96, 1.2, 12)
    top = ground(4, 104, 5.2)
    line(s, top, [(8, 84), (46, 84)], EDGE)
    rows(s, top, 8, 72, (58, 54, 60), 7)
    line(s, top, [(8, 51), (52, 51)], DETAIL)
    line(s, top, [(6, 52), (54, 50)], BOLD)
    line(s, top, [(8, 43), (44, 43)], BOLD)
    rows(s, top, 8, 32, (60, 50, 56, 30), 7)
    s.tube([(92, 100, 6.5), (92, 20, 6.5)], 2.4)
    s.tube([(92, 20, 6.5), (92, 13, 6.5)], .9)
