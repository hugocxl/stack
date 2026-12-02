from math import cos, radians, sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A budget pie chart stands as three wedge blocks of different heights, marked with a house, a shopping basket and a fuel pump."


def wedge(a0, a1, r=70, cx=0, cy=0):
    return [(cx, cy)] + [(cx + r*cos(radians(a0 + (a1 - a0)*k/24)), cy + r*sin(radians(a0 + (a1 - a0)*k/24))) for k in range(25)]


def draw(s):
    parts = ((180, 380, 14, EDGE), (20, 110, 26, EDGE), (110, 180, 38, BOLD))
    for a0, a1, h, ink in parts:
        mid = radians((a0 + a1)/2)
        ox, oy = 6*cos(mid), 6*sin(mid)
        s.solid(wedge(a0, a1, 70, ox, oy), 0, h, ink=ink)
    for (a0, a1, h, ink), kind in zip(parts, ("house", "basket", "pump")):
        mid = radians((a0 + a1)/2)
        x, y = 44*cos(mid), 44*sin(mid)
        f = top(s, x, y, h)
        if kind == "house":
            f.loop([(-8, -6), (8, -6), (8, 4), (0, 10), (-8, 4)], ink)
            f.rect(-2, -6, 4, 6, 0, DETAIL)
        elif kind == "basket":
            f.loop([(-9, 2), (9, 2), (6, -7), (-6, -7)], ink)
            f.line([(-5, 2), (0, 9), (5, 2)], ink)
        else:
            f.rect(-6, -8, 10, 16, 1, ink)
            f.rect(-4, 0, 6, 5, .5, DETAIL)
            f.line([(4, 4), (8, 4), (8, -6)], ink)
