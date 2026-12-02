from math import cos, radians, sin

from shapely.geometry import MultiPoint

from geometry import project
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, arc_pts, rod, side

DESCRIPTION = "A megaphone with a pistol grip points its flared bell to the right, three sound arcs spreading from its mouth."


def ring(x, r, y=0, z=60):
    return [(x, y + r*cos(radians(a)), z + r*sin(radians(a))) for a in range(0, 360, 8)]


def draw(s):
    s.box(18, -5, 8, 14, 10, 40, 3)                          # grip
    rod(s, (-10, 0, 60), (20, 0, 60), 10)                    # body
    rings = [ring(20, 10), ring(90, 34)]
    hull = MultiPoint([project(p) for r in rings for p in r]).convex_hull
    s.layers.append((hull.boundary, hull, EDGE))
    mouth = ring(90, 34)
    s.line(mouth + mouth[:1], BOLD)
    s.line(ring(90, 28) + ring(90, 28)[:1], DETAIL)
    s.line(ring(30, 13) + ring(30, 13)[:1], DETAIL)
    for i, r in enumerate((40, 48, 56)):
        x = 100 + i*10
        s.line([(x, r*cos(radians(a)), 60 + r*sin(radians(a))) for a in range(30, 151, 5)], EDGE if i < 2 else DETAIL)
    rod(s, (-14, 0, 60), (-10, 0, 60), 7)
