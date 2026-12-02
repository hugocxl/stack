from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import hcyl, panel

DESCRIPTION = "A framed corkboard holds pinned notes, the decision card in the middle pinned in bold with a check."


def pinhead(s, x, y, z):
    hcyl(s, x, y, z, 1, 3, "y")
    hcyl(s, x, y + 3, z, 3, 3, "y")


def draw(s):
    board = panel(s, 0, 0, 0, 120, 84, 6, 2)
    board.box(5, 5, 110, 74, 0, DETAIL)
    for (u, v, w, h) in ((14, 46, 26, 22), (78, 48, 28, 20), (16, 14, 24, 20), (80, 12, 26, 24)):
        n = panel(s, u, 1, v, w, h, 1)
        n.rows(4, h - 6, (w - 10, w - 14), 4)
        pinhead(s, u + w/2, 1, v + h - 3)
    d = panel(s, 44, 2, 22, 32, 40, 1.4, 0, BOLD)
    d.glyph("check", 16, 18, 8, BOLD)
    d.line([(6, 6), (26, 6)], DETAIL)
    pinhead(s, 60, 2, 58)
