from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A small desktop display sits on its own base plate inside the dashed walls of an open-frame sandbox."


def draw(s):
    W, D, H = 130, 100, 120
    s.box(-10, -10, 0, W + 20, D + 20, 6, 4)
    for x, y in ((0, 0), (W, 0), (0, D)):
        s.line([(x, y, 6), (x, y, H)], GUIDE, dashed=True)
    s.line([(0, 0, H), (W, 0, H), (W, D, H), (0, D, H), (0, 0, H)], GUIDE, dashed=True)
    s.line([(W, D, 6), (W, D, H)], DETAIL, dashed=True)
    g = monitor(s, 20, 60, 6, 90, 58)
    browser(g, 82, 50)
    g.rect(26, 8, 50, 28, 2, BOLD)
    s.line([(0, D, 6), (W, D, 6), (W, 0, 6)], DETAIL, dashed=True)
