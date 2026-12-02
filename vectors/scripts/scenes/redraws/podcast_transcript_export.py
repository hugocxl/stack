from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import sheet
from scenes.redraws._kit import arrow

DESCRIPTION = "A printed episode transcript marked with a microphone lies over a second page, a bold arrow leading down from it."


def draw(s):
    sheet(s, 6, -8, 0, 70, 92, 1)
    f = sheet(s, 0, 0, 1, 70, 92, 1, fold=12)
    f.oval(14, 78, 4, 5.5, EDGE)
    f.line([(14, 71), (14, 68)], EDGE)
    f.line([(8, 78), (8, 76), (14, 72), (20, 76), (20, 78)], DETAIL)
    for j in range(8):
        f.line([(28 if j > 5 else 8, 12 + j*8), (62, 12 + j*8)], DETAIL)
    arrow(s, [(35, 100, 0), (35, 134, 0)], BOLD, 10)
