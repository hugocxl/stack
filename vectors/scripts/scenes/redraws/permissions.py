from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import hcyl, panel, slab, spanel, upright_key

DESCRIPTION = "A wall key cabinet stands open with keys on rows of hooks, one admin key hanging in bold."


def draw(s):
    back = panel(s, 0, 2, 0, 84, 104, 2)
    spanel(s, 2, 16, 0, 14, 104, 2)
    for j, zz in enumerate((80, 48, 16)):
        back.line([(6, zz + 10), (78, zz + 10)], DETAIL)
        for i in range(4):
            x = 14 + i*18
            hcyl(s, x, 2, zz + 6, 1.2, 8, "y")
            if (i, j) != (2, 2):
                upright_key(s, x, 9, zz + 1, 20, 4.5, BOLD if (i, j) == (1, 1) else EDGE)
    slab(s, 0, 2, 0, 84, 14, 2)
    slab(s, 0, 2, 102, 84, 14, 2)
    spanel(s, 84, 16, 0, 14, 104, 2)
    door = spanel(s, 86, 98, 0, 82, 104, 2, 1)
    door.box(4, 4, 74, 96, 1, DETAIL)
    door.line([(76, 48), (76, 58)], EDGE)
