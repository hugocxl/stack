from scenes.redraws._kit import arrow
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, front, monitor

DESCRIPTION = "A desktop display and a rack server are joined by one cable laid on the floor, with arrowheads running both ways."


def draw(s):
    for z in (0, 22):
        s.box(110, 40, z, 60, 50, 22, 2)
        f = front(s, 110, 90, z)
        f.rect(6, 6, 24, 10, 1.5, DETAIL)
        f.circle(52, 11, 1.8, DETAIL)
    g = monitor(s, 0, 0, 0, 90, 60)
    browser(g, 82, 52, sidebar=False)
    g.rules(8, 34, [40, 30, 44], 6, DETAIL)
    path = [(45, 14, 0), (45, 110, 0), (140, 110, 0), (140, 92, 0)]
    s.line(path, BOLD)
    arrow(s, [(60, 110, 0), (100, 110, 0)], BOLD, 6)
    arrow(s, [(100, 110, 0)][0:0] + [(45, 80, 0), (45, 50, 0)], BOLD, 6)
