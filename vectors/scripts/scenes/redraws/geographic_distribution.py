from math import cos, radians, sin

from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, oval, turned

DESCRIPTION = "A desk globe on a half-meridian bracket carries three pins spread over different regions."

R = 40
C = (0, 0, 58)


def visible(points):
    """Keep the runs of a sphere curve on the hemisphere that faces the viewer."""
    runs, run = [], []
    for p in points:
        if (p[0] - C[0]) + (p[1] - C[1]) + (p[2] - C[2])*.95 > 2:
            run.append(p)
        elif run:
            runs.append(run)
            run = []
    if run:
        runs.append(run)
    return runs


def draw(s):
    turned(s, [(.1, 0), (22, 0), (22, 3), (14, 5), (4, 7), (3, 12)], 0, 0, 0, steps=2)
    s.tube([(0, 0, 10), (0, 0, 16)], 2.6)
    # The bracket: a half meridian ring in the y-z plane behind the globe.
    bracket = [(-1, R + 6)]
    s.tube([(0, (R + 5)*cos(radians(a)), C[2] + (R + 5)*sin(radians(a))) for a in range(-120, 121, 6)], 2.2)
    globe = [(R*cos(radians(a)), C[2] - R + R + R*sin(radians(a))) for a in range(-90, 91, 6)]
    turned(s, [(max(r, .1), z - C[2] + R) for r, z in globe], 0, 0, C[2] - R, steps=1)
    for lat in (-35, 0, 35):
        r, z = R*cos(radians(lat)), C[2] + R*sin(radians(lat))
        for run in visible([(r*cos(radians(a)), r*sin(radians(a)), z) for a in range(0, 361, 4)]):
            s.line(run, DETAIL if lat == 0 else GUIDE)
    for plane in ("xz", "yz"):
        ring = [(R*cos(radians(a)), 0, C[2] + R*sin(radians(a))) if plane == "xz" else
                (0, R*cos(radians(a)), C[2] + R*sin(radians(a))) for a in range(0, 361, 4)]
        for run in visible(ring):
            s.line(run, GUIDE)
    s.tube([(0, -6, C[2] + R + 1), (0, -6, C[2] + R + 7)], 1.6)
    # Three pins stand out of the globe's surface; the nearest one is the focus.
    for lat, lon, ink in ((30, 20, EDGE), (-20, 75, EDGE), (12, 45, BOLD)):
        p = [R*cos(radians(lat))*cos(radians(lon)), R*cos(radians(lat))*sin(radians(lon)), C[2] + R*sin(radians(lat))]
        s.line([(p[0], p[1], p[2]), (p[0], p[1], p[2] + 9)], ink)
        turned(s, [(.1, -2.6), (2.6, 0), (.1, 2.6)], p[0], p[1], p[2] + 11.5, ink=ink, steps=3)
