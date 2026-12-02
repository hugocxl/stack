from geometry import BOLD, DETAIL
from scenes.redraws._s6 import panel, slab, spanel, tilted

DESCRIPTION = "A recipe tin with its lid flipped back holds a row of index cards, a revised card raised in bold."


def draw(s):
    tilted(s, 0, 0, 40, 90, 60, -20, 2, 3)
    slab(s, 0, 0, 0, 90, 64, 2, 3)
    panel(s, 0, 2, 0, 90, 40, 2, 2)
    for k in range(7):
        c = panel(s, 4, 10 + k*7, 2, 82, 44, .6, 1)
        if k % 3 == 0:
            c.raise_(8 + k*8, 42, 16, 6, .3, 1)
    card = panel(s, 4, 60, 22, 82, 50, .8, 1, BOLD)
    card.rows(6, 42, (34,), 5)
    for j in range(4):
        card.line([(6, 32 - j*6), (54 - (j % 2)*10, 32 - j*6)], DETAIL)
    card.line([(44, 26), (74, 20)], BOLD)
    panel(s, 0, 64, 0, 90, 40, 2, 2)
    spanel(s, 90, 64, 0, 62, 40, 2, 2)
