from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, line, rows, rrect
from scenes.redraws._s7 import monitor

DESCRIPTION = "A desktop monitor shows a workspace with a persistent navigation sidebar and a grid of panels, a closed lock badge on its top corner."


def draw(s):
    screen = monitor(s, 116, 76)
    w, h = 108, 66
    line(s, screen, [(0, h - 9), (w, h - 9)], DETAIL)
    for k in range(3):
        circle(s, screen, 5 + k*4, h - 4.5, 1, DETAIL)
    line(s, screen, [(28, 0), (28, h - 9)], EDGE)
    for i in range(6):
        v = h - 17 - i*8
        rrect(s, screen, 4, v - 2, 4, 4, 1, BOLD if i == 1 else DETAIL)
        line(s, screen, [(11, v), (24 if i % 2 else 20, v)], BOLD if i == 1 else DETAIL)
    for c in range(2):
        for r in range(2):
            u, v = 33 + c*37, 4 + r*25
            rrect(s, screen, u, v, 33, 21, 2, EDGE)
            rows(s, screen, u + 4, v + 15, (20, 14), 5)
    badge(s, "lock", 112, 10, 92, 13)
