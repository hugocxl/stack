from math import cos, radians, sin

from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fx, fy, rrect, seg

DESCRIPTION = "A wall-mounted isolator box has its big side lever pulled smoothly down to off, its lamp dark."


def draw(s):
    W, D, H = 56, 40, 80
    s.box(0, 0, 0, W, D, H, 3)
    f = fy(0, D, 0)
    rrect(s, f, 6, 6, W - 12, H - 12, 2, DETAIL)
    circle(s, f, W/2, H - 18, 5, EDGE)
    circle(s, f, W/2, H - 18, 2.4, DETAIL)
    for v in (40, 34, 28):
        seg(s, f, (14, v), (W - 14, v))
    side = fx(W, D, 0)
    circle(s, side, D/2, H/2, 9, EDGE)
    # The lever pivots on the right side and hangs down and forward.
    p = (W + 4, D/2, H/2)
    tip = (W + 4, D/2 + 34*sin(radians(30)), H/2 - 34*cos(radians(30)))
    s.tube([(W, D/2, H/2), p], 4)
    s.tube([p, tip], 2.6, BOLD)
    s.tube([(tip[0] - 2, tip[1], tip[2]), (tip[0] + 10, tip[1], tip[2])], 4, BOLD)
    for a in (-60, 60):
        q = (W + .1, D/2 - 15*sin(radians(a)), H/2 + 15*cos(radians(a)))
        s.line([q, (q[0], q[1] - 3*sin(radians(a)), q[2] + 3*cos(radians(a)))], DETAIL)
