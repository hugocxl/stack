from geometry import rounded
from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, rod, top

DESCRIPTION = "A courier's handheld signature pad shows a van header and a fresh signature on its line, its stylus tethered beside it, with a check badge."


def draw(s):
    d = top(s, 0, 140, 0)
    d.plate(rounded(0, 0, 80, 140, 12), 10)
    d.rect(8, 40, 64, 90, 4, DETAIL)
    d.rect(14, 108, 24, 14, 2, EDGE)
    d.circle(19, 107, 2.4, EDGE)
    d.circle(33, 107, 2.4, EDGE)
    d.rules(44, 120, [20, 14], 5)
    d.rules(14, 96, [50, 40], 6, GUIDE)
    d.line([(14, 56), (66, 56)], DETAIL)
    d.line([(16 + t, 60 + 4*((t*5) % 7 > 3) - 2*((t*3) % 5 > 2)) for t in range(0, 40, 2)], BOLD)
    for i in range(3):
        d.key(10 + i*22, 10, 18, 18, 2, 4)
    rod(s, (90, 40, 0), (90, 110, 0), 2.4)
    badge(s, "check", 86, 146, 20, 12)
