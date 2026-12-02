from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "A clinic hours sign on a post with a weighted base shows a medical cross above ruled time slots, the open slot bold, with a clock badge."


def draw(s):
    s.box(-24, -24, 0, 48, 48, 8, 6)
    rod(s, (0, 0, 8), (0, 0, 70), 3.2)
    b = front(s, -46, 6, 70)
    b.plate([(0, 0), (92, 0), (92, 76), (0, 76)], 6)
    b.rect(4, 4, 84, 68, 2, DETAIL)
    c = b.at(0, 0, 0).raised([(40, 50), (52, 50), (52, 56), (58, 56), (58, 68), (52, 68), (52, 62)][0:0] +
                             [(39, 52), (45, 52), (45, 46), (51, 46), (51, 52), (57, 52), (57, 58), (51, 58), (51, 64), (45, 64), (45, 58), (39, 58)], 1.6, BOLD)
    for i in range(4):
        v = 36 - i*8
        b.rect(10, v - 2.5, 14, 5, 1.5, DETAIL)
        b.line([(30, v), (80, v)], BOLD if i == 1 else DETAIL)
    badge(s, "clock", 50, 10, 140, 12)
