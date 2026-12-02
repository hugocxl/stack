from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A desktop display shows a web page with a landscape hero and text columns, and a raised eye key on its title bar."


def draw(s):
    g = monitor(s, 0, 0, 0, 120, 78)
    w, h = 112, 70
    browser(g, w, h, sidebar=False)
    g.rect(6, 28, 58, 32, 2, EDGE)
    g.line([(6, 28), (24, 46), (34, 38), (48, 52), (64, 34)], DETAIL)
    g.circle(16, 52, 3, DETAIL)
    g.rules(70, 56, [36, 30, 36, 24], 6)
    for i in range(3):
        g.rect(6 + i*36, 6, 32, 16, 2, GUIDE)
    k = g.key(w - 24, h - 8, 18, 7, 2.4, 2)
    k.line([(w - 21 + a, h - 4.5 + .55*b) for a, b in [(0, 0), (2, 2.2), (6, 3), (10, 2.2), (12, 0), (10, -2.2), (6, -3), (2, -2.2), (0, 0)]], BOLD)
    k.circle(w - 15, h - 4.5, 1.1, BOLD)
