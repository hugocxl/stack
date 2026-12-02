from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor, profile

DESCRIPTION = "A desktop workspace shows two member avatars in its title bar above shared panes, with a check badge beside them."


def draw(s):
    g = monitor(s, 0, 0, 0, 124, 80)
    w, h = 116, 72
    browser(g, w, h)
    profile(g, 82, h - 4.5, 3.6, BOLD)
    profile(g, 92, h - 4.5, 3.6, BOLD)
    for i in range(2):
        for j in range(2):
            g.rect(34 + i*40, 8 + j*26, 36, 22, 2, DETAIL)
    badge(s, "check", 116, 4, 92, 12)
