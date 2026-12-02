from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, laptop

DESCRIPTION = "An open laptop shows a browser page dimmed behind a sign-in panel, with a clock badge over the window's upper-right corner."


def draw(s):
    deck, g = laptop(s, 0, 0, 0, 120, 78, 76)
    w, h = 110, 66
    browser(g, w, h, sidebar=False)
    g.rules(6, 50, [90, 80, 96, 70, 86], 6, GUIDE)
    g.rect(32, 14, 46, 34, 3, BOLD)
    g.rect(38, 32, 34, 6, 2, DETAIL)
    g.rect(38, 22, 34, 6, 2, DETAIL)
    badge(s, "clock", 112, -4, 76, 12)
