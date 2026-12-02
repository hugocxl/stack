from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, watch

DESCRIPTION = "A smartwatch on its banded strap shows a pulse trace on its screen and carries a lock badge."


def wearable(s, state, art="pulse"):
    g = watch(s, 0, 0, 0, 48, 56)
    if art == "pulse":
        g.line([(4, 22), (12, 22), (15, 30), (19, 12), (23, 34), (27, 18), (29, 22), (36, 22)], BOLD)
        g.rules(6, 40, [16], 4, GUIDE)
    else:
        g.rect(6, 12, 13, 22, 3, EDGE)
        g.line([(10, 15), (15, 15)], DETAIL)
        from scenes.redraws._s9 import arc_pts
        for r in (5, 9, 13):
            g.line(arc_pts(22, 23, r, -40, 40, 8), BOLD)
    badge(s, state, 48, 6, 6, 11)


def draw(s):
    wearable(s, "lock")
