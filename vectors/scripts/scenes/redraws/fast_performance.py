from math import cos, radians, sin

from scenes.redraws._kit import coin
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, oval

DESCRIPTION = "A stopwatch with a crown and side pusher shows its hand sweeping past a dense ring of ticks."


def draw(s):
    R, cz = 46, 50
    s.tube([(0, -4, cz + R + 2), (0, -4, cz + R + 12)], 4)
    s.box(-8, -8, cz + R + 12, 16, 8, 6, 2)
    s.tube([(R*.6, -4, cz + R*.8), (R*.6 + 6, -4, cz + R*.8 + 6)], 3)
    coin(s, 0, 0, cz, R, depth=10)
    face = lambda u, v: (u, .02, cz + v)
    s.line([face(a, b) for a, b in oval(0, 0, R - 5, R - 5, count=90)], DETAIL)
    for k in range(60):
        a = radians(90 - k*6)
        r0 = R - 8 if k % 5 else R - 12
        s.line([face((R - 6)*cos(a), (R - 6)*sin(a)), face(r0*cos(a), r0*sin(a))], DETAIL if k % 5 else EDGE)
    s.line([face(a, b - 16) for a, b in oval(0, 0, 8, 8, count=40)], DETAIL)
    s.line([face(0, -16), face(4, -11)], DETAIL)
    a = radians(90 - 50)
    s.line([face(-8*cos(a), -8*sin(a)), face((R - 10)*cos(a), (R - 10)*sin(a))], BOLD)
    s.line([face(a2, b2) for a2, b2 in oval(0, 0, 2.2, 2.2, count=20)], BOLD)
