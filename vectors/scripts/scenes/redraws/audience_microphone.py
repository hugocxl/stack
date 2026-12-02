from math import cos, radians, sin, sqrt

from scenes.redraws._s0 import BOLD, DETAIL, EDGE, sphere, turned

DESCRIPTION = "A handheld microphone stands on its tapered grip under a domed, crosshatched grille."

C = (0, 0, 66)
R = 15


def visible(points):
    """Split points on the ball into runs on the side that faces the viewer."""
    runs, run = [], []
    for p in points:
        if sum(p[k] - C[k] for k in range(3)) > 1.5:
            run.append(p)
        elif run:
            runs.append(run)
            run = []
    if run:
        runs.append(run)
    return [r for r in runs if len(r) > 1]


def draw(s):
    turned(s, [(4.2, 0), (4.6, 4), (6.2, 38), (7.4, 42)], steps=3)
    turned(s, [(8.6, 42), (8.6, 50)], 0, 0, 0, steps=1)
    s.ellipse(0, 0, 50, 8.6, 8.6, EDGE, -45, 135)
    s.line([(4.4, 4.4, 26), (4.2, 4.2, 31)], DETAIL)
    sphere(s, *C, R, BOLD)
    x, y, z = C
    for c in (-10, -5, 0, 5, 10):
        rho = sqrt(R*R - c*c)
        for points in (
            [(x + c, y + rho*cos(radians(t)), z + rho*sin(radians(t))) for t in range(0, 361, 6)],
            [(x + rho*cos(radians(t)), y + c, z + rho*sin(radians(t))) for t in range(0, 361, 6)],
        ):
            for run in visible(points):
                s.line(run, DETAIL)
