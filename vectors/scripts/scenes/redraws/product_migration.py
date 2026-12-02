from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, hcyl, tube

DESCRIPTION = "A hand truck tilted on its wheels carries a stack of moving boxes, the top box in bold."


def draw(s):
    hcyl(s, -4, 30, 10, 10, 6, "y")
    for x in (-2, 52):
        tube(s, [(x, 14, 2), (x, 14, 120)], 1.8, EDGE)
    tube(s, [(-2, 14, 120), (52, 14, 120)], 1.8, EDGE)
    for zz in (40, 80):
        tube(s, [(-2, 14, zz), (52, 14, zz)], 1.2, EDGE)
    block(s, -4, 14, 0, 60, 30, 3)
    for k, (w, h) in enumerate(((52, 34), (48, 30), (42, 28))):
        zz = 3 + sum((34, 30, 28)[:k])
        b = block(s, 2 + (52 - w)/2, 18, zz, w, 26, h, 0, BOLD if k == 2 else EDGE)
        b.line([(w/2 - 6, 0), (w/2 - 6, 26)], DETAIL)
        front(s, 2 + (52 - w)/2, 44, zz).box(4, h - 10, 14, 6, .5, DETAIL)
    hcyl(s, 56, 30, 10, 10, 6, "x")
    s.disk(59, 30, 10, .1, .1, .1)
