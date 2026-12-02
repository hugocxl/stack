from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, laptop, profile

DESCRIPTION = "An open laptop's browser shows a signed-in profile with a ticked keep-me-signed-in box, and a clock badge on the screen corner."


def draw(s):
    deck, g = laptop(s, 0, 0, 0, 120, 78, 76)
    w, h = 110, 66
    browser(g, w, h, sidebar=False)
    profile(g, 55, 38, 12, EDGE)
    g.rect(36, 10, 8, 8, 1.5, BOLD)
    g.glyph("check", 40, 14, 3, BOLD)
    g.line([(48, 14), (76, 14)], DETAIL)
    badge(s, "clock", 112, -4, 76, 12)
