from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, coin_stack, slab, tilted

DESCRIPTION = "A petty cash box stands open, its lid raised on the hinge, with coins in the tray cups and a reimbursed note in bold."


def draw(s):
    lid = tilted(s, 0, 0, 30, 100, 64, 18, 3, 3)
    lid.raise_(36, 44, 28, 5, 2.5, 2)
    lid.box(6, 6, 88, 52, 2, DETAIL)
    box = block(s, 0, 0, 0, 100, 66, 30, 3)
    box.box(3, 3, 94, 60, 1, DETAIL)
    for i in range(4):
        s.ring(15 + i*22, 50, 30, 9, 9, 4, 1.2)
    coin_stack(s, 15, 50, 30, 7, 2)
    coin_stack(s, 37, 50, 30, 7, 3)
    coin_stack(s, 59, 50, 30, 7, 1)
    for k in range(3):
        slab(s, 8 + k*2, 10 + k*2, 30 + k*1.4, 80, 26, 1.2, 1, BOLD if k == 2 else EDGE)
    note = slab(s, 12, 14, 34.2, 80, 26, .8, 1, BOLD)
    note.oval(40, 13, 8, 8, DETAIL)
    note.rows(6, 20, (14,), 5)
