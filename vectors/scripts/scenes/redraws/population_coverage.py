from geometry import BOLD, DETAIL
from scenes.redraws._s6 import house, slab

DESCRIPTION = "A town model on a base shows three rows of houses inside a bold coverage ring, one house left outside it."


def draw(s):
    base = slab(s, 0, 0, 0, 130, 110, 4, 4)
    base.oval(54, 50, 50, 40, BOLD)
    for j in range(3):
        for i in range(3):
            house(s, 20 + i*24, 18 + j*24, 4, 14, 12, 8, 6)
    house(s, 106, 86, 4, 14, 12, 8, 6)
    base.line([(0, 104), (130, 104)], DETAIL)
