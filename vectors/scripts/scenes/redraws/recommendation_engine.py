from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, panel, picture

DESCRIPTION = "A bookshop shelf holds a row of spines, one recommended book turned face-out on a stand with a bold star tag."


def draw(s):
    panel(s, -4, 0, 0, 150, 84, 3)
    block(s, -4, 0, 0, 150, 40, 4)
    widths = (8, 10, 7, 9, 8, 11, 7, 9, 8)
    x = 2
    for i, w in enumerate(widths):
        h = 54 + (i*7) % 14
        block(s, x, 8, 4, w - .8, 26, h, 0)
        f = front(s, x, 34, 4)
        f.line([(1.5, h - 8), (w - 2.3, h - 8)], DETAIL)
        f.line([(1.5, 10), (w - 2.3, 10)], DETAIL)
        x += w
    block(s, 96, 16, 4, 40, 10, 3, 1)
    c = panel(s, 98, 24, 7, 36, 52, 3, 1)
    picture(c, 5, 18, 26, 22)
    c.rows(5, 12, (20,), 5)
    t = panel(s, 120, 30, 40, 20, 14, 1, 2, BOLD)
    t.glyph("star", 10, 7, 5.5, BOLD)
