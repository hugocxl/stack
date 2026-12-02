from scenes.redraws._kit import warning
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, profile, smartphone

DESCRIPTION = "A smartphone in a desk stand shows an account pictogram above masked sign-in fields, and a warning triangle stands against its corner."


def draw(s):
    g = smartphone(s, 0, 0, 0, 54, 104)
    profile(g, 24, 70, 12, BOLD)
    for v in (42, 28):
        g.rect(6, v - 5, 36, 10, 2, DETAIL)
        for k in range(6):
            g.circle(12 + k*5, v, 1.2, EDGE)
    g.rect(10, 8, 28, 8, 3, EDGE)
    warning(s, 60, 14, 0, 34)
