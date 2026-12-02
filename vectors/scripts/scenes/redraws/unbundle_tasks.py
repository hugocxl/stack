from scenes.redraws._kit import arrow
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "Two task cards slide out from a clipped stack, each following its own arrow to a separate place."


def card(s, x, y, z, ink=EDGE):
    c = top(s, x, y + 44, z)
    c.plate([(0, 0), (60, 0), (60, 44), (0, 44)], 2.4, ink)
    c.rect(6, 28, 10, 10, 1.5, DETAIL)
    c.rules(22, 34, [30, 22], 5)
    c.rules(6, 16, [44, 36], 5, GUIDE)
    return c


def draw(s):
    for k in range(3):
        c = card(s, 0, 0, k*2.4)
    clip = c.at(0, 0, 0)
    clip.raised([(24, 38), (36, 38), (36, 50), (24, 50)], 2.4)
    card(s, 120, -40, 0, BOLD)
    card(s, 100, 70, 0)
    arrow(s, [(64, 10, 0), (112, -6, 0)][0:1] + [(110, 10, 0)], EDGE, 6)
    arrow(s, [(40, 52, 0), (40, 86, 0), (94, 86, 0)], EDGE, 6)
