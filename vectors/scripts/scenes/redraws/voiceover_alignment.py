from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor
from math import sin

DESCRIPTION = "On an editing display, a bold playhead crosses a cut in the video track at the exact start of the voice track below it."


def draw(s):
    g = monitor(s, 0, 0, 0, 130, 80)
    w, h = 122, 72
    browser(g, w, h, sidebar=False)
    g.rect(30, 36, 60, 24, 2, DETAIL)
    g.line([(30, 36), (48, 52), (60, 44), (90, 58)], GUIDE)
    g.rect(4, 18, 54, 12, 1.5, EDGE)
    g.rect(58, 18, 60, 12, 1.5, EDGE)
    for i in range(1, 6):
        g.line([(4 + i*9, 18), (4 + i*9, 30)], GUIDE)
        g.line([(58 + i*10, 18), (58 + i*10, 30)], GUIDE)
    g.rect(58, 4, 60, 12, 1.5, EDGE)
    g.line([(60 + t, 10 + 4*sin(t*.9)*sin(t/12)) for t in range(0, 56)], DETAIL)
    g.line([(58, 2), (58, 34)], BOLD)
    g.loop([(55, 34), (61, 34), (58, 30)], BOLD)
