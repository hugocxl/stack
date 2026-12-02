from scenes.redraws._kit import arrow
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg, wheel_x

DESCRIPTION = "A padded picture crate stands strapped on a hand truck, an arrow showing its route out."


def draw(s):
    # Hand truck: two rails and a toe plate.
    for y in (0, 34):
        s.tube([(0, y, 4), (0, y, 110), (-8, y, 124)], 2)
    s.tube([(-8, 0, 124), (-8, 34, 124)], 2)
    s.box(0, -2, 0, 22, 38, 3, .8)
    # The crate leaning on the rails.
    s.box(2, -4, 3, 16, 42, 96, 1.5)
    f = fy(2, 38, 3)
    side = lambda u, v: (18, 38 - u, 3 + v)
    for v in (12, 48, 84):
        s.line([side(1, v), side(41, v)], EDGE)
    for u in (1, 41):
        s.line([side(u, 4), side(u, 92)], DETAIL)
    s.line([side(6, 8), side(36, 88)], DETAIL)
    s.line([side(36, 8), side(6, 88)], DETAIL)
    s.line([(18.2, 30, 60), (18.2, 24, 66), (18.2, 18, 60)], BOLD)
    for v in (30, 70):
        s.box(1, -5, v, 19, 44, 3, .4, ink=BOLD if v == 30 else EDGE)
    for y in (-6, 40):
        wheel_x(s, -2, y, 10, 10, 4)
    arrow(s, [(30, 20, 0), (76, 20, 0)], BOLD, 6)
