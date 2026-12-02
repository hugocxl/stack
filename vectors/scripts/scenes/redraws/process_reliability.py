from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, circle, gear, prism

DESCRIPTION = "Three meshing gears turn on axles across a mounting plate, the driving gear in bold."


def cog(s, x, y, z, r, teeth, ink=EDGE, phase=0):
    from math import cos, radians, sin
    pts = []
    for u, v in gear(r, teeth):
        a = radians(phase)
        pts.append((x + u*cos(a) - v*sin(a), y + u*sin(a) + v*cos(a), z))
    prism(s, pts, (0, 0, 6), ink, sharp=False)
    s.line([(x + a, y + b, z + 6.05) for a, b in circle(r*.55) + circle(r*.55)[:1]], DETAIL)
    s.disk(x, y, z + 6, 4, 4, 5)


def draw(s):
    p = block(s, -10, -10, 0, 150, 96, 4, 3)
    for u, v in ((4, 4), (136, 4), (4, 82), (136, 82)):
        p.oval(u, v, 2, 2, DETAIL)
    cog(s, 28, 26, 4, 26, 16, EDGE)
    cog(s, 72, 52, 4, 20, 12, EDGE, 15)
    cog(s, 108, 30, 4, 16, 10, BOLD, 6)
