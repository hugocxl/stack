from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, hcyl, side, tube

DESCRIPTION = "A tabletop radio with a speaker grille and a tuning dial window, its pointer set to the station in bold."


def draw(s):
    tube(s, [(100, 10, 60), (124, 10, 110)], 1, EDGE)
    block(s, 0, 0, 0, 120, 44, 64, 6)
    f = front(s, 0, 44, 0)
    f.box(6, 8, 50, 46, 6, EDGE)
    for j in range(7):
        f.line([(12, 14 + j*6), (50, 14 + j*6)], DETAIL)
    f.box(62, 34, 52, 20, 2, EDGE)
    for i in range(9):
        f.line([(66 + i*5.6, 46), (66 + i*5.6, 50 if i % 2 else 52)], DETAIL)
    f.line([(66, 42), (110, 42)], DETAIL)
    f.line([(86, 38), (86, 52)], BOLD)
    for x in (74, 102):
        hcyl(s, x, 44, 18, 7, 5, "y")
    side(s, 120, 44, 0).rows(8, 50, (28, 28, 28, 28), 6)
