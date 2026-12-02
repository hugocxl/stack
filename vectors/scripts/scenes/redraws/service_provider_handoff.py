from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, clipboard, top

DESCRIPTION = "A technician's work order on a clipboard has a wrench heading and job rows, an open-end wrench lies in front, and a transfer badge sits at its corner."


def draw(s):
    p = clipboard(s, 0, 0, 0, 86, 112)
    p.loop([(12, 74), (16, 70), (30, 84), (34, 82), (38, 88), (34, 92), (32, 90), (29, 93), (33, 96), (27, 96), (24, 92), (25, 87), (12, 74)], BOLD)
    p.rules(46, 90, [28, 20], 6)
    for i in range(4):
        p.rect(10, 52 - i*12, 8, 8, 1.5, DETAIL)
        p.line([(24, 56 - i*12), (70, 56 - i*12)], DETAIL)
    w = top(s, 10, 70, 0)
    w.plate([(0, 4), (50, 4), (50, 9), (0, 9)], 2)
    w.plate([(50, 0), (62, 0), (62, 4), (56, 6.5), (62, 9), (62, 13), (50, 13)], 2)
    badge(s, "arrow", 92, 10, 22, 12)
