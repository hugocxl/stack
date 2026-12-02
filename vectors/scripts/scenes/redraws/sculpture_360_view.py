from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE, oval
from scenes.redraws._kit import arrow

DESCRIPTION = "A standing ring sculpture on its plinth sits on a graduated turntable, a bold orbit arrow wrapping around it."


def ring_sculpture(s, x, y, z, *, scale=1):
    """A standing abstract ring with its lower arc seated on a square plinth."""
    s.box(x - 20 * scale, y - 17 * scale, z, 40 * scale, 34 * scale,
          12 * scale, 2 * scale)
    path = [
        (x + u * scale, y, z + v * scale)
        for u, v in oval(0, 35, 15, 20, count=64)
    ]
    s.tube(path, 4.3 * scale, EDGE)


def draw(s):
    s.disk(0, 0, 0, 46, 46, 3, DETAIL)
    for a in range(0, 360, 30):
        s.line([(41*cos(radians(a)), 41*sin(radians(a)), 3), (45*cos(radians(a)), 45*sin(radians(a)), 3)], DETAIL)
    orbit = [(x, y, 3) for x, y in oval(0, 0, 36, 36, 215, 480, 70)]
    arrow(s, orbit, BOLD, head=8)
    ring_sculpture(s, 0, 0, 3)
