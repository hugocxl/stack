from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A desktop display shows an empty workspace with dashed placeholder panes, and a plus badge on its upper corner."


def draw(s):
    g = monitor(s, 0, 0, 0, 124, 80)
    w, h = 116, 72
    browser(g, w, h)
    for i in range(2):
        for j in range(2):
            g.rect(34 + i*40, 8 + j*28, 36, 24, 2, DETAIL, dashed=True)
    g.rect(4, 49, 22, 7, 2, DETAIL, dashed=True)
    badge(s, "plus", 124, 4, 92, 12)
