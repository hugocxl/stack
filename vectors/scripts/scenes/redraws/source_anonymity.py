from geometry import rounded
from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, top

DESCRIPTION = "An identification card lies flat with a raised fingerprint panel, and a slash badge stands over that panel."


def draw(s):
    c = top(s, 0, 80, 0)
    c.plate(rounded(0, 0, 130, 80, 6), 2.4)
    c.rect(0, 64, 130, 10, 0, GUIDE)
    p = c.key(10, 12, 44, 46, 1.4, 4)
    for r in (6, 10, 14, 18):
        p.line(arc_pts(32, 32, r, 200, 520, 30), DETAIL)
    c.rules(64, 50, [52, 40, 46, 30], 8)
    badge(s, "slash", 34, 84, 14, 13)
