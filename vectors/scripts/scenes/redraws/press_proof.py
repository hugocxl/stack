from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import picture, sheet, turned

DESCRIPTION = "A printer's loupe stands on a press proof with crop marks and a colour bar, the bar's patch under the lens in bold."


def draw(s):
    f = sheet(s, 0, 0, 0, 110, 84, .8)
    picture(f, 14, 14, 50, 40)
    f.rows(72, 18, (26, 22, 26, 18, 24), 6)
    for u, v in ((8, 8), (102, 8), (8, 76), (102, 76)):
        f.line([(u - 6 if u < 50 else u + 6, v), (u, v)], DETAIL)
        f.line([(u, v - 6 if v < 50 else v + 6), (u, v)], DETAIL)
    for i in range(8):
        f.box(14 + i*8, 62, 7, 7, 0, BOLD if i == 5 else DETAIL)
    turned(s, [(12, 0), (12, 6), (11, 7), (8, 18), (8.5, 26), (.1, 27)], 72, 70, .8)
    s.line([(72 + 12*__import__("math").cos(a/57.3), 70 + 12*__import__("math").sin(a/57.3), 2) for a in range(-40, 141, 10)], DETAIL)
