from math import cos, radians, sin

from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect

DESCRIPTION = "A tripod turnstile between two cabinets holds one arm across the lane, the reader lamp lit on the near cabinet."


def draw(s):
    for y in (-30, 40):
        s.box(0, y, 0, 70, 14, 52, 3)
        f = fy(0, y + 14, 0)
        rrect(s, f, 6, 6, 58, 30, 2, DETAIL)
        rrect(s, f, 50, 40, 12, 7, 1.5, BOLD if y == 40 else DETAIL)
    # Tripod arms on a hub on the inner face of the far cabinet.
    hub = (35, -16, 44)
    for a in (210, 330):
        s.tube([hub, (35 + 30*cos(radians(a)), -16 + 0, 44 + 30*sin(radians(a)))], 2.2)
    s.tube([hub, (35, 20, 44)], 2.2, BOLD)
    s.solid([(31, -18), (39, -18), (39, -14), (31, -14)], 38, 12, crease=False)
