from scenes.redraws._s4 import *

DESCRIPTION = "A jump arc leaps over the folds of a map from a start dot to a destination pin."


def draw(s):
    faces = map_fold(s, 0, 0, 0, 3, 50, 96, 10)
    for at in faces:
        for k in range(3):
            path(s, at, smooth([(4, 18 + k*30), (20, 26 + k*30), (34, 20 + k*30), (48, 28 + k*30)], 3), GUIDE)
    a = faces[0](14, 48)
    b = faces[2](36, 48)
    circle(s, faces[0], 14, 48, 3, BOLD)
    arc_pts = [(a[0] + (b[0] - a[0])*t, a[1], a[2] + (b[2] - a[2])*t + 70*sin(radians(180*t))) for t in [k/30 for k in range(31)]]
    s.line(arc_pts[:-3], BOLD)
    (ax, ay, az), (bx, by, bz) = arc_pts[-4], arc_pts[-1]
    s.line([(bx - 6, by, bz + 8), (bx, by, bz + 1), (bx + 3, by, bz + 10)], BOLD)
    pin(s, b[0], b[1], b[2], 10, EDGE)
