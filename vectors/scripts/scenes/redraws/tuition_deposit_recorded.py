from geometry import rounded
from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, lean, top

DESCRIPTION = "A card payment terminal prints a tuition receipt with a mortarboard letterhead and a boxed total, and carries a check badge."


def draw(s):
    s.solid(rounded(0, 0, 64, 110, 10), 0, 14, top=rounded(0, 4, 64, 102, 10))
    t = top(s, 0, 104, 14)
    t.rect(8, 50, 48, 30, 3, EDGE)
    for j in range(4):
        for i in range(3):
            t.key(10 + i*16, 6 + j*11, 12, 7, 1.4, 2)
    t.rect(10, 88, 44, 4, 2, DETAIL)
    r = lean(s, 10, 8, 14, 8)
    r.plate([(0, 0), (44, 0), (44, 76)] + [(44 - 4*k, 76 + (3 if k % 2 else 0)) for k in range(12)], .8)
    r.loop([(14, 62), (22, 66), (30, 62), (22, 58)], EDGE)
    r.line([(16, 58), (16, 61)], EDGE)
    r.line([(28, 58), (28, 61)], EDGE)
    r.rules(6, 48, [32, 26, 32], 6)
    r.rect(6, 18, 32, 9, 1.5, BOLD)
    badge(s, "check", 60, 10, 70, 11)
