from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, side

DESCRIPTION = "A hinged knee brace stands upright with padded thigh and shin cuffs, a bold kneecap ring and side hinges, with a clock badge for the next session."


def draw(s):
    s.ring(0, 0, 0, 22, 18, 16, 3)
    s.ellipse(0, 0, 8, 22, 18, DETAIL, 0, 180)
    for x in (-23, 23):
        s.box(x - 2, -3, 14, 4, 6, 70, 1.5)
    s.ring(0, 0, 70, 25, 20, 18, 3)
    s.ellipse(0, 0, 79, 25, 20, DETAIL, 0, 180)
    hinge = side(25, 0, 49)
    s.face([hinge.at(6*cos(radians(a)), 6*sin(radians(a))) for a in range(0, 360, 12)], EDGE)
    circle(s, hinge, 0, 0, 2, EDGE)
    # Kneecap ring on the front of the brace.
    front = [(9*cos(radians(a)), 20, 49 + 11*sin(radians(a))) for a in range(0, 360, 10)]
    s.tube(front + front[:1], 2.2, BOLD)
    badge(s, "clock", 40, 10, 96, 12)
