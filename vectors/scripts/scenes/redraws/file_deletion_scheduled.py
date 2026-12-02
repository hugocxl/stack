from scenes.redraws._kit import badge
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, oval, turned
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "A manila folder drops toward a slatted wire wastebasket, with a clock badge on the basket's rim."


def draw(s):
    R0, R1, H = 22, 30, 50
    body = turned(s, [(R0, 0), (R1, H)], 0, 0, 0)
    for k in range(-40, 140, 12):
        from math import cos, radians, sin
        a = radians(k)
        s.line([(R0*cos(a), R0*sin(a), 2), (R1*cos(a), R1*sin(a), H - 2)], DETAIL)
    s.line([(a, b, H) for a, b in oval(0, 0, R1 - 2, R1 - 2, count=80)], EDGE)
    # The folder drops in from above the rim.
    at = left_face(-24, 2, 58)
    plate(s, at, [(0, 0), (46, 0), (46, 34), (30, 34), (28, 38), (16, 38), (14, 34), (0, 34)], 1, (0, -1, 0), BOLD)
    s.line([at(4, 30), at(30, 30)], DETAIL)
    s.line([(-1, 2, 52), (-1, 2, 57)], DETAIL, dashed=True)
    badge(s, "clock", 24, 24, H - 4, 11)
