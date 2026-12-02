from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A desktop display shows a three-column table whose selected column carries a raised eye toggle set into its header."


def draw(s):
    g = monitor(s, 0, 0, 0, 120, 82)
    w, h = 112, 74
    browser(g, w, h, sidebar=False)
    g.rect(6, 6, w - 12, 56, 2, EDGE)
    for x in (40, 74):
        g.line([(x, 6), (x, 62)], DETAIL)
    g.line([(6, 52), (w - 6, 52)], DETAIL)
    for i in range(6):
        v = 46 - i*7
        g.line([(10, v), (32, v)], GUIDE)
        g.line([(44, v), (66, v)], EDGE)
        g.line([(78, v), (100, v)], GUIDE)
    k = g.key(48, 53.5, 18, 7, 2.4, 2)
    k.line([(51 + a, 57 + .55*b) for a, b in [(0, 0), (2, 2.2), (6, 3), (10, 2.2), (12, 0), (10, -2.2), (6, -3), (2, -2.2), (0, 0)]], BOLD)
    k.circle(57, 57, 1.1, BOLD)
    g.rect(40, 6, 34, 56, 0, BOLD)
