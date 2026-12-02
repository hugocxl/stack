from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arrow2, browser, monitor

DESCRIPTION = "An ultrawide display stretches a page column out to its edges, a double-ended arrow spanning between two dashed original margins."


def draw(s):
    g = monitor(s, 0, 0, 0, 180, 62)
    w, h = 172, 54
    browser(g, w, h, sidebar=False)
    for x in (52, 120):
        g.line([(x, 2), (x, h - 11)], DETAIL, dashed=True)
    g.rect(6, 6, w - 12, 30, 2, EDGE)
    g.rules(12, 30, [148, 136, 150, 120], 5, GUIDE)
    arrow2(g, [(w/2, 40), (8, 40)], BOLD, 5)
    arrow2(g, [(w/2, 40), (w - 8, 40)], BOLD, 5)
