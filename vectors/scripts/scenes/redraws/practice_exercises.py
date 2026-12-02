from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import panel, slab, spanel

DESCRIPTION = "An open index-card file box holds practice flashcards behind tabbed dividers, the front card raised in bold."


def draw(s):
    slab(s, 0, 0, 0, 80, 74, 2, 1)
    panel(s, 0, 2, 0, 80, 30, 2)
    for k in range(8):
        y = 10 + k*7
        h = 40 if k % 3 else 46
        c = panel(s, 4, y, 2, 72, h, .8, 1, EDGE)
        if k % 3 == 0:
            c.raise_(8 + (k//3)*20, h - 2, 16, 8, .4, 1)
    card = panel(s, 4, 68, 18, 72, 44, .8, 1, BOLD)
    card.rows(8, 34, (40, 30), 6)
    card.box(8, 6, 16, 12, 1, DETAIL)
    card.box(28, 6, 16, 12, 1, DETAIL)
    card.box(48, 6, 16, 12, 1, BOLD)
    panel(s, 0, 74, 0, 80, 30, 2)
    spanel(s, 80, 74, 0, 74, 30, 2)
