from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, slab, tube, xz

DESCRIPTION = "Three plinths step up like stairs, each planting a milestone flag, the highest flag bold with a check badge."


def draw(s):
    for k in range(3):
        x, h = k*34, 14 + 18*k
        s.box(x, 0, 0, 30, 30, h, 2)
        s.line([(x + 4, 30, 4), (x + 12, 30, 4)], DETAIL)
        ink = BOLD if k == 2 else EDGE
        tube(s, [(x + 8, 15, h), (x + 8, 15, h + 44)], 1.2, ink)
        slab(s, xz(x + 8, 15, h + 28), [(0, 0), (22, 0), (17, 7), (22, 14), (0, 14)], 1.6, ink)
    badge(s, "check", 104, 24, 74, 9)
