from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line

DESCRIPTION = "A thick energy-mix disc is split into a raised solar sector tiled with panel cells and a lower wind sector carrying a small turbine."


def sector(a0, a1, r, x=0, y=0):
    return [(x, y)] + [(x + r*cos(radians(a)), y + r*sin(radians(a))) for a in range(a0, a1 + 1, 6)]


def draw(s):
    s.solid(sector(130, 360, 50), 0, 8)
    s.solid(sector(0, 130, 50, 4, 4), 0, 16)
    # Solar cells on the raised sector.
    for r in (18, 30, 42):
        s.line([(4 + r*cos(radians(a)), 4 + r*sin(radians(a)), 16.02) for a in range(4, 127, 4)], DETAIL)
    for a in (30, 65, 100):
        s.line([(4 + 8*cos(radians(a)), 4 + 8*sin(radians(a)), 16.02), (4 + 48*cos(radians(a)), 4 + 48*sin(radians(a)), 16.02)], DETAIL)
    s.line([(4 + 42*cos(radians(a)), 4 + 42*sin(radians(a)), 16.02) for a in range(40, 61, 4)], BOLD)
    # Wind turbine on the lower sector, its rotor on the x-z plane.
    x, y = -24, -18
    s.disk(x, y, 8, 5, 5, 2)
    s.tube([(x, y, 10), (x, y, 64)], 1.6)
    s.box(x - 3, y - 6, 62, 6, 8, 5, 1.5)
    hub = (x, y + 2, 64.5)
    for a in (90, 210, 330):
        tip = (x + 26*cos(radians(a)), y + 2, 64.5 + 26*sin(radians(a)))
        s.tube([hub, tip], 1.6, EDGE)
    s.disk(x, y + 2, 63, 2.4, 2.4, 3, EDGE)
