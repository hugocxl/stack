from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, laptop

DESCRIPTION = "An open laptop displays a new workspace with a sidebar, a toolbar and cards, and a check badge on the window's title bar."


def draw(s):
    deck, g = laptop(s, 0, 0, 0, 120, 78, 76)
    w, h = 110, 66
    browser(g, w, h)
    for i in range(2):
        for j in range(2):
            g.rect(32 + i*38, 8 + j*24, 34, 20, 2, EDGE if (i, j) != (0, 1) else BOLD)
            g.rules(36 + i*38, 22 + j*24, [20, 14], 4, GUIDE)
    badge(s, "check", 108, -4, 76, 11)
