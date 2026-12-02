from scenes.redraws._s1 import BOLD, DETAIL, EDGE, cyl, rr, top, turned
from scenes.redraws._kit import coin

DESCRIPTION = "A coin drops through the slotted lid of a glass donation jar already holding a pile of coins."


def draw(s):
    turned(s, [(22, 0), (24, 3), (24, 52), (20, 58), (18, 60)], 0, 0, 0)
    for k in range(5):
        cyl(s, -8 + (k % 2)*12, -4 + k*2, 2 + (k//2)*3.2, 7, 3)
    for k in range(4):
        cyl(s, 6 - k*3, 6 + k, 2 + k*3.2, 7, 3)
    s.ellipse(0, 0, 22, 24, 24, DETAIL, -40, 130)
    cyl(s, 0, 0, 60, 19, 5)
    lid = top(0, 0, 65)
    rr(s, lid, -10, -2, 20, 4, 1.5, EDGE)
    coin(s, 0, 0, 82, 9, 2.4, BOLD)
