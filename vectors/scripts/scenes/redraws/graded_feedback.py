from math import cos, radians, sin

from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg

DESCRIPTION = "A desk meter shows five graded segments on its arc scale, its needle resting in the fourth."


def draw(s):
    W, D, H = 96, 40, 66
    s.box(0, 0, 0, W, D, H, 4)
    s.box(-3, -3, 0, W + 6, D + 6, 6, 2)
    f = fy(0, D, 0)
    rrect(s, f, 6, 12, W - 12, H - 18, 3, EDGE)
    cx, cz, R = W/2, 18, 36
    for k in range(5):
        a0, a1 = 160 - k*28, 160 - k*28 - 22
        arc = lambda r, a: f(cx + r*cos(radians(a)), cz + r*sin(radians(a)))
        pts = [arc(R, a0 - t*(a0 - a1)/8) for t in range(9)] + [arc(R - 7, a1 + t*(a0 - a1)/8) for t in range(9)]
        s.line(pts + pts[:1], BOLD if k == 3 else DETAIL)
    a = radians(160 - 3*28 - 11)
    s.line([f(cx, cz), f(cx + (R - 3)*cos(a), cz + (R - 3)*sin(a))], BOLD)
    for k in range(3):
        s.box(12 + k*14, D, 4, 8, 3, 4, 1)
