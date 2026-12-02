from geometry import BOLD, DETAIL, EDGE, GUIDE, rounded
from scenes.redraws._kit import badge
from scenes.redraws._s9 import rod, top
from scenes.redraws.undo_unavailable import strike

DESCRIPTION = "A tablet lies flat with a stylus finishing a line of handwriting on its note page, and carries a slashed sync badge."


def draw(s):
    t = top(s, 0, 110, 0)
    t.plate(rounded(0, 0, 90, 110, 8), 5)
    t.rect(5, 5, 80, 100, 5, DETAIL)
    for i in range(8):
        t.line([(12, 92 - i*10), (78, 92 - i*10)], GUIDE)
    t.line([(14 + k*2, 82 + (3 if k % 4 == 1 else -2 if k % 4 == 3 else 0)) for k in range(24)], EDGE)
    t.line([(14 + k*2, 72 + (3 if k % 4 == 1 else -2 if k % 4 == 3 else 0)) for k in range(14)], BOLD)
    rod(s, (44, 38, 9), (110, 38, 9), 2.4)
    s.line([(44, 36, 9), (40, 38, 7), (44, 40, 9)], EDGE)
    badge(s, "refresh", 100, 112, 20, 12)
    strike(s, (100, 112.3, 20), 12)
