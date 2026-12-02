from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor, turned

DESCRIPTION = "A test flask of liquid stands on the desk in front of a desktop display showing a staging browser window with a dashed banner."


def draw(s):
    g = monitor(s, 0, 0, 0, 124, 80)
    w, h = 116, 72
    browser(g, w, h, sidebar=False)
    g.rect(4, 52, w - 8, 8, 2, EDGE, dashed=True)
    g.rect(6, 8, 50, 38, 2, DETAIL)
    g.rules(62, 40, [44, 36, 46, 30], 7, GUIDE)
    turned(s, [(18, 0), (18, 2), (15, 8), (6, 26), (5, 38), (6, 40), (.01, 40)], 104, 30, 0)
    s.ellipse(104, 30, 12, 13.5, 13.5, BOLD)
