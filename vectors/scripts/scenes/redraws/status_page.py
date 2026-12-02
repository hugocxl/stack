from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A desktop status dashboard lists three service rows with green-light dots and uptime bars, beneath a large operational check badge."


def draw(s):
    g = monitor(s, 0, 0, 0, 124, 80)
    w, h = 116, 72
    browser(g, w, h, sidebar=False)
    g.rect(4, 46, 60, 14, 2, BOLD)
    g.rules(8, 53, [40], 0, EDGE)
    for i in range(3):
        v = 34 - i*12
        g.circle(10, v, 2.4, EDGE)
        g.line([(16, v), (40, v)], DETAIL)
        for k in range(14):
            g.line([(48 + k*4.6, v - 3), (48 + k*4.6, v + 3)], DETAIL if (i, k) != (1, 9) else BOLD)
    badge(s, "check", 96, 4, 76, 14)
