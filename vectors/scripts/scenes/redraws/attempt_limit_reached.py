from math import cos, radians, sin

from shapely.geometry import Polygon

from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, slab, xy

from scenes.redraws._sf import BACK, arc_arrow, plate
from scenes.redraws._w3 import Surface


def retry_ring(s, *, start=-62, end=-290):
    """A retry loop plate (kept for figures outside this one that build on it)."""
    face = Surface(s, (0, 0, 40), rise=(0, 1.155), across=(.577, -.577))
    plate(s, lambda u, v: face.point(u, v), arc_arrow(start, end, 34, 7, 11), 5, BACK)
    return face


DESCRIPTION = "A thick retry arrow loops around a token tray whose three sockets are all empty, ending at an X badge."


def draw(s):
    cx, cy, R, w = 40, 30, 56, 9
    band = [(cx + (R + w/2)*cos(radians(a)), cy + (R + w/2)*sin(radians(a)), 0) for a in range(150, 451, 6)]
    head = 451
    tip = [(cx + (R + w*1.3)*cos(radians(head)), cy + (R + w*1.3)*sin(radians(head)), 0),
           (cx + R*cos(radians(head + 14)), cy + R*sin(radians(head + 14)), 0),
           (cx + (R - w*1.3)*cos(radians(head)), cy + (R - w*1.3)*sin(radians(head)), 0)]
    inner = [(cx + (R - w/2)*cos(radians(a)), cy + (R - w/2)*sin(radians(a)), 0) for a in range(450, 149, -6)]
    ring = band + tip + inner
    slab(s, xy(0, 0, 3), [(x, y) for x, y, _ in ring], 3, BOLD)
    s.box(0, 14, 0, 80, 32, 10, 6)
    for k in range(3):
        x = 14 + 26*k
        s.ellipse(x, 30, 10, 8, 8, EDGE)
        s.ellipse(x, 30, 10, 5.4, 5.4, DETAIL, 180, 360)
    badge(s, "x", cx + 16, cy + R + 10, 12, 10)
