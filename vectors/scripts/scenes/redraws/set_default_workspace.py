from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A desktop display shows a workspace switcher sidebar with its selected entry bold, a check badge beside that entry."


def draw(s):
    g = monitor(s, 0, 0, 0, 124, 80)
    w, h = 116, 72
    browser(g, w, h)
    for i in range(5):
        v = 52 - i*10
        g.rect(4, v - 3, 22, 7, 2, BOLD if i == 1 else GUIDE)
    for i in range(2):
        for j in range(2):
            g.rect(34 + i*40, 8 + j*28, 36, 24, 2, DETAIL)
    badge(s, "check", 0, 4, 64, 11)
