from scenes.redraws._s4 import *

DESCRIPTION = "A tall graduated cylinder carries a ring clamp at its target height, the liquid level still below it."


def draw(s):
    r, h = 18, 130
    s.box(-30, -30, 0, 60, 60, 6, 4)
    turned(s, [(r, 6), (r, h), (r + 3, h + 2), (r + 3, h + 4)], 0, 0, 0, steps=2)
    s.ellipse(0, 0, h + 4, r, r, DETAIL)
    for k in range(1, 12):
        zz = 6 + k*h/12.5
        span = 24 if k % 2 == 0 else 12
        s.line([(r*cos(radians(a)), r*sin(radians(a)), zz) for a in range(45 - span, 46 + span, 4)], DETAIL)
    s.line([(r*cos(radians(a)), r*sin(radians(a)), 62) for a in range(-45, 136, 5)], EDGE)
    zt = 6 + 9*h/12.5
    s.ring(0, 0, zt - 3, r + 7, r + 7, 6, 4, BOLD)
    s.box(r + 5, -4, zt - 3, 22, 8, 6, 2, BOLD)
    s.disk(r + 28, 0, zt - 4, 4, 4, 8, BOLD)
    s.line([(r*cos(radians(45)), r*sin(radians(45)), 64), (r*cos(radians(45)), r*sin(radians(45)), zt - 4)], GUIDE, dashed=True)
