from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s7 import rod_y

DESCRIPTION = "A cash tray is divided into three compartments of unequal size, each holding coin stacks in proportion to its share, the largest share in bold."


def stack(s, x, y, n, ink=EDGE):
    for i in range(n):
        s.disk(x, y, 4 + i*3, 7, 7, 3, ink if i == n - 1 else EDGE)


def draw(s):
    s.box(0, 0, 0, 130, 70, 4, 3)
    s.box(0, 0, 4, 130, 3, 18, 1)
    s.box(0, 0, 4, 3, 70, 18, 1, DETAIL)
    for x in (70, 104):
        s.box(x, 3, 4, 2.5, 64, 14, .8, DETAIL)
    for x, y, n in ((18, 20, 7), (40, 20, 6), (18, 48, 6), (40, 48, 7), (88, 22, 4), (88, 48, 3), (117, 34, 2)):
        stack(s, x, y, n, BOLD if x in (18, 40) else EDGE)
    s.box(127, 0, 4, 3, 70, 18, 1)
    s.box(0, 67, 4, 130, 3, 10, 1)
