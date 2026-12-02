from geometry import BOLD, DETAIL
from scenes.redraws._s6 import coin_stack, house, slab

DESCRIPTION = "A model house stands on a signed option cheque beside a stack of deposit coins, the top coin in bold."


def draw(s):
    c = slab(s, 0, 0, 0, 140, 70, 1.2, 1)
    c.rows(8, 60, (50,), 5)
    c.line([(80, 18), (130, 18)], DETAIL)
    c.box(96, 46, 36, 12, 1, DETAIL)
    f = house(s, 14, 14, 1.2, 46, 36, 30, 20)
    f.box(18, 0, 10, 18, 0, DETAIL)
    f.box(4, 14, 8, 8, 0, DETAIL)
    f.box(34, 14, 8, 8, 0, DETAIL)
    top = coin_stack(s, 104, 30, 1.2, 13, 5)
    top.oval(0, 0, 9, 9, BOLD)
