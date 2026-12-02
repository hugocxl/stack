from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A transcript lies flat with a separate speaker-label column, and a raised eye key marks that column's heading."


def draw(s):
    p = top(s, 0, 120, 0)
    p.plate([(0, 0), (100, 0), (100, 120), (0, 120)], 1.2)
    p.line([(30, 6), (30, 104)], DETAIL)
    for i in range(6):
        v = 92 - i*15
        p.rect(6, v - 3, 18, 7, 1.5, EDGE)
        p.rules(36, v + 3, [56, 44], 5, GUIDE)
    k = p.key(4, 104, 24, 12, 2.4, 3, BOLD)
    k.line([(9 + a, 110 + .6*b) for a, b in [(0, 0), (2, 2.4), (7, 3.4), (12, 2.4), (14, 0), (12, -2.4), (7, -3.4), (2, -2.4), (0, 0)]], BOLD)
    k.circle(16, 110, 1.4, BOLD)
