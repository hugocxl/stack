from scenes.redraws._kit import arrow
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, post, turned, wheel

DESCRIPTION = "A room service cart with a cloche-covered plate on its top shelf rolls forward along a short arrow."


def draw(s):
    W, D = 96, 50
    for x in (2, W - 2):
        for y in (2, D - 2):
            post(s, x, y, 6, 60, 1.6)
    s.box(0, 0, 22, W, D, 3, 1.5)
    s.box(0, 0, 62, W, D, 3, 1.5)
    s.tube([(-6, 4, 66), (-6, D - 4, 66)], 1.6)
    s.line([(-6, 4, 66), (0, 4, 64)], EDGE)
    s.line([(-6, D - 4, 66), (0, D - 4, 64)], EDGE)
    for x in (4, W - 4):
        for y in (4, D - 4):
            s.disk(x, y, 0, 3, 3, 6)
    s.disk(46, 26, 65, 22, 22, 1.4)
    turned(s, [(19, 0), (18, 8), (13, 16), (6, 19), (.1, 20)], 46, 26, 66.4, ink=BOLD)
    s.disk(46, 26, 86, 2, 2, 3, ink=BOLD)
    s.box(24, 10, 25, 16, 12, 10, 1)
    s.box(56, 16, 25, 22, 22, 6, 2)
    arrow(s, [(W + 8, 26, 0), (W + 44, 26, 0)], BOLD, 6)
