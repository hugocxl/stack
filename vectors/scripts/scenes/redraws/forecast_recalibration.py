from math import cos, radians, sin

from scenes.redraws._kit import coin
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, oval

DESCRIPTION = "An aneroid barometer on a desk stand has its brass set-needle turned to a new reading beside the indicator hand."


def draw(s):
    s.box(-30, -14, 0, 60, 24, 6, 2)
    s.box(-6, -8, 6, 12, 8, 18, 1)
    R, cz = 42, 64
    coin(s, 0, 0, cz, R, depth=9)
    face = lambda u, v: (u, .02, cz + v)
    s.line([face(a, b) for a, b in oval(0, 0, R - 5, R - 5, count=96)], EDGE)
    for k in range(41):
        a = radians(220 - k*6.5)
        r0 = R - 10 if k % 5 == 0 else R - 8
        s.line([face((R - 6)*cos(a), (R - 6)*sin(a)), face(r0*cos(a), r0*sin(a))], DETAIL)
    s.line([face(R*.55*cos(radians(a)), R*.55*sin(radians(a))) for a in range(200, 339, 4)], DETAIL)
    a = radians(120)
    s.line([face(-6*cos(a), -6*sin(a)), face((R - 12)*cos(a), (R - 12)*sin(a))], EDGE)
    b = radians(62)
    s.line([face(0, 0), face((R - 8)*cos(b), (R - 8)*sin(b))], BOLD)
    s.line([face(a2, b2) for a2, b2 in oval(0, 0, 3, 3, count=24)], BOLD)
    # The setting knob at the centre of the glass.
    s.tube([(0, 0, cz), (0, 6, cz)], 2.4)
