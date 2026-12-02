from geometry import BOLD, EDGE
from scenes.redraws._s6 import badge, block, slab, tube

DESCRIPTION = "A bulldog clip holds a short stack of recently used notes, the top note in bold, beside a clock badge."


def draw(s):
    for k in range(4):
        n = slab(s, k*3, -k*4, k*1.4, 80, 96, 1, 0, BOLD if k == 3 else EDGE)
    n.rows(8, 50, (60, 54, 62, 40, 56), 7)
    block(s, 20, -18, 6, 40, 14, 4, 2)
    for x in (26, 54):
        tube(s, [(x, -12, 10), (x, -12, 22), (x, -30, 28)], 1.4, EDGE)
    tube(s, [(26, -30, 28), (54, -30, 28)], 1.4, EDGE)
    badge(s, "clock", 104, 96, 16, 13)
