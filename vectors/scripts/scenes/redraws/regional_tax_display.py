from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line, plate, rows

DESCRIPTION = "A receipt printer feeds out a long checkout receipt whose percentage tax row is ruled in bold just above the total."


def draw(s):
    s.box(0, 0, 0, 70, 60, 26, 6)
    s.box(10, 34, 26, 50, 22, 2, 2, DETAIL)
    s.box(64, 50, 10, 3, 6, 6, 1, DETAIL)
    s.disk(60, 56, 26, 2, 2, 1, DETAIL)
    paper = front(14, 40, 26)
    plate(s, paper, 0, 0, 42, 84, .6, .5)
    line(s, paper, [(0, 84), (3, 81), (6, 84), (9, 81), (12, 84), (15, 81), (18, 84), (21, 81), (24, 84),
                    (27, 81), (30, 84), (33, 81), (36, 84), (39, 81), (42, 84)], EDGE)
    rows(s, paper, 6, 72, (18, 0, 24, 20, 28, 16), 6)
    for v in (60, 54, 48, 42):
        line(s, paper, [(32, v), (37, v)], DETAIL)
    line(s, paper, [(5, 30), (37, 30)], DETAIL)
    line(s, paper, [(6, 24), (12, 24)], BOLD)
    line(s, paper, [(8, 21), (10, 27)], BOLD)
    line(s, paper, [(28, 24), (37, 24)], BOLD)
    line(s, paper, [(6, 14), (18, 14)], EDGE)
    line(s, paper, [(26, 14), (37, 14)], EDGE)
    line(s, paper, [(6, 12), (37, 12)], DETAIL)
