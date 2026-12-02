from math import cos, radians, sin

from scenes.redraws._s3 import BOLD, DETAIL, EDGE, oval, turned

DESCRIPTION = "A graduated measuring cylinder on a hex foot is filled most of the way, its fill level marked bold."


def draw(s):
    s.solid([(22*cos(radians(a)), 22*sin(radians(a))) for a in range(0, 360, 60)], 0, 5)
    turned(s, [(15, 0), (15, 104), (17, 106), (16, 108)], 0, 0, 5)
    s.solid([(14, -3), (22, -3), (22, 3), (14, 3)], 109, 1.5, crease=False)
    for k in range(1, 20):
        z = 5 + k*5
        a0, a1 = (25, 65) if k % 5 else (10, 80)
        s.line([(15*cos(radians(a)), 15*sin(radians(a)), z) for a in range(a0, a1 + 1, 3)], DETAIL)
    s.line([(a, b, 82) for a, b in oval(0, 0, 14.6, 14.6, 135, 315, 40)], DETAIL)
    s.line([(a, b, 82) for a, b in oval(0, 0, 15, 15, -45, 135, 40)], BOLD)
