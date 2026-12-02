from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import ground, line, rrect

DESCRIPTION = "An open leather wallet holds a row of stepped payment cards, the front card with its chip in bold, with a refresh badge for the recurring charge."


def draw(s):
    s.box(0, 0, 0, 120, 80, 4, 6)
    s.box(0, 0, 4, 120, 6, 18, 3)
    for i in range(3):
        y = 14 + i*14
        s.box(8, y, 4 + i*2, 104, 60 - i*14, 2, 4, EDGE if i < 2 else BOLD)
    top = ground(8, 80, 8.1)
    s.box(68, 10, 4, 52, 70, 6, 4)
    rrect(s, ground(68, 80, 10), 6, 6, 40, 58, 3, DETAIL)
    card = ground(8, 74, 10.02)
    rrect(s, card, 10, 18, 12, 9, 1.5, BOLD)
    line(s, card, [(10, 8), (40, 8)], DETAIL)
    badge(s, "refresh", 112, 4, 40, 12)
