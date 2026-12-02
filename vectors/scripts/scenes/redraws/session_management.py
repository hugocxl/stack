from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, laptop, profile, smartphone

DESCRIPTION = "An open laptop and a phone in a desk stand both show signed-in profiles, and a check badge marks the phone as the current device."


def draw(s):
    deck, g = laptop(s, 0, 0, 0, 120, 78, 76)
    browser(g, 110, 66, sidebar=False)
    profile(g, 30, 34, 13, EDGE)
    g.rules(52, 40, [40, 30], 7, DETAIL)
    p = smartphone(s, 132, 70, 0, 40, 76)
    profile(p, 17, 44, 10, BOLD)
    p.rules(8, 24, [18], 4, DETAIL)
    badge(s, "check", 178, 72, 80, 11)
