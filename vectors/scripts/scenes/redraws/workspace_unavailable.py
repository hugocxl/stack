from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A desktop display shows a workspace with file, editor and inspector panes greyed out, and carries an X badge on its title bar."


def draw(s):
    g = monitor(s, 0, 0, 0, 128, 80)
    w, h = 120, 72
    browser(g, w, h)
    g.line([(w*.76, 0), (w*.76, h - 9)], GUIDE)
    for i in range(7):
        g.line([(34, 54 - i*7), (34 + (40 if i % 3 else 52), 54 - i*7)], GUIDE)
    for i in range(3):
        g.rect(w*.79, 46 - i*14, 20, 10, 1.5, GUIDE)
    g.rect(28, 22, 54, 22, 3, BOLD)
    g.line([(34, 33), (76, 33)], DETAIL)
    badge(s, "x", 124, 2, 90, 12)
