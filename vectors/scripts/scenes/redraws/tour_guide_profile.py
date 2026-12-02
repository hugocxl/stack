from geometry import rounded
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "A guide credential in a clear holder hangs from a woven lanyard clip, a mountain trail in its photo window above profile lines."


def draw(s):
    for x0 in (10, 54):
        rod(s, (x0, -4, 160), (32 - 3*(1 if x0 < 30 else -1), -4, 108), 3)
    h = front(s, 0, 0, 0)
    s.box(26, -6, 100, 12, 6, 10, 2)
    rod(s, (32, -3, 96), (32, -3, 100), 2)
    h.plate(rounded(0, 0, 64, 92, 6), 3)
    h.rect(26, 84, 12, 3, 1.5, DETAIL)
    card = h.at(0, 0, 0)
    c = card.raised(rounded(4, 4, 56, 76, 4), .8)
    c.rect(8, 44, 48, 30, 2, EDGE)
    c.line([(8, 44), (20, 60), (28, 52), (40, 68), (56, 48)], DETAIL)
    c.line([(12, 46), (22, 50), (30, 49), (40, 56)], BOLD)
    c.circle(16, 22, 7, EDGE)
    c.rules(28, 28, [24, 18, 22], 6)
