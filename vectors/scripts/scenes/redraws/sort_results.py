from scenes.redraws._kit import arrow
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "Four result bars lie in a sorting tray in increasing length from back to front, beside a bold downward sort arrow."


def draw(s):
    t = top(s, 0, 110, 0)
    t.plate(__import__("geometry").rounded(0, 0, 160, 110, 6), 8)
    for i, L in enumerate((50, 76, 100, 124)):
        y = 14 + i*22
        s.box(10, y, 8, L, 14, 8, 3, BOLD if i == 3 else EDGE)
        top(s, 10, y + 14, 16).circle(7, 7, 2.4, DETAIL)
    arrow(s, [(146, 10, 8), (146, 96, 8)], BOLD, 8)
