from math import sin

from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, front, rod, top

DESCRIPTION = "A strip-chart recorder feeds out paper printed with a wavy signal and evenly spaced sample stems, its pen arm resting on the trace."


def draw(s):
    s.box(0, 0, 0, 70, 90, 40, 4)
    f = front(s, 0, 90, 0)
    f.rect(8, 8, 30, 12, 2, DETAIL)
    for x in (48, 58):
        f.circle(x, 14, 3, EDGE)
    paper = top(s, 70, 80, 30)
    paper.plate([(0, 0), (100, 0), (100, 64), (0, 64)], .8)
    for k in range(10):
        paper.line([(k*10 + 5, 4), (k*10 + 5, 60)], GUIDE)
    wave = lambda x: 32 + 18*sin(x/12)
    paper.line([(x, wave(x)) for x in range(0, 101, 2)], DETAIL)
    for k in range(10):
        x = k*10 + 5
        paper.line([(x, 32), (x, wave(x))], BOLD)
        paper.circle(x, wave(x), 1.4, BOLD)
    rod(s, (70, 50, 40), (70, 50, 44), 3)
    rod(s, (70, 50, 42), (75, 50, 42), 2)
    s.box(4, 6, 40, 62, 78, 4, 3)
