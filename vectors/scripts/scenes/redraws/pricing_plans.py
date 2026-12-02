from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front

DESCRIPTION = "Three product boxes of rising size stand on a stepped podium, the middle plan's box in bold."


def draw(s):
    steps = ((0, 14), (40, 26), (80, 8))
    for x, h in steps:
        block(s, x, 0, 0, 40, 44, h)
    for i, ((x, h), w) in enumerate(zip(steps, (22, 28, 34))):
        b = block(s, x + (40 - w)/2, 22 - w/2, h, w, w*.8, w*.9, 0, BOLD if i == 1 else EDGE)
        b.line([(w/2, 0), (w/2, w*.8)], DETAIL)
        f = front(s, x + (40 - w)/2, 22 - w/2 + w*.8, h)
        f.box(w*.2, w*.25, w*.6, w*.3, 1, DETAIL)
