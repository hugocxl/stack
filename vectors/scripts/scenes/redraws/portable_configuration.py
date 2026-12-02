from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, slab

DESCRIPTION = "A flash drive carrying a set of slider settings lies flat, its connector pointing out, one slider knob in bold."


def draw(s):
    plug = block(s, 92, 12, 3, 22, 26, 10)
    for y in (6, 16):
        plug.box(8, y, 6, 4, 0, DETAIL)
    body = slab(s, 0, 0, 0, 94, 50, 16, 8)
    for j, k in enumerate((.3, .7, .5)):
        v = 12 + j*13
        body.line([(10, v), (78, v)], DETAIL)
        cap = body.raise_(10 + 68*k - 4, v - 3.5, 8, 7, 2.5, 2, BOLD if j == 1 else EDGE)
        del cap
    front(s, 0, 50, 0).line([(10, 8), (24, 8)], DETAIL)
