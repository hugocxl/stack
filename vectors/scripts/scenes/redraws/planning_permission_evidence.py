from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import hcyl, sheet

DESCRIPTION = "A planning drawing lies unrolled beside its drawing tube, a house plan on it with the extension outlined in bold."


def draw(s):
    hcyl(s, -6, -16, 6, 6, 140, "x")
    f = sheet(s, 0, 0, 0, 130, 90, .8)
    f.box(20, 16, 56, 50, 0, EDGE)
    f.line([(48, 16), (48, 44), (20, 44)], DETAIL)
    f.line([(48, 52), (76, 52)], DETAIL)
    f.box(76, 30, 30, 36, 0, BOLD)
    f.line([(20, 76), (106, 76)], DETAIL)
    for u in (20, 106):
        f.line([(u, 73), (u, 79)], DETAIL)
    f.box(96, 78, 30, 8, 0, DETAIL)
    hcyl(s, 0, 104, 7, 7, 130, "x")
