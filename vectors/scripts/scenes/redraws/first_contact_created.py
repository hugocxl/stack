from math import cos, radians, sin

from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, drum_x, fx, panel, seg
from scenes.redraws._sf import right_face

DESCRIPTION = "A rotary card file fans its contact cards around a drum, a new card standing raised at the top."


def draw(s):
    # Base and two side cheeks with the knob axle along x.
    s.box(0, -30, 0, 80, 60, 6, 3)
    s.box(4, -10, 6, 6, 20, 34, 1.5)
    s.tube([(10, 0, 38), (70, 0, 38)], 2)
    # Cards stand radially on the drum, each in a y-z plane.
    for k, a in enumerate(range(160, 19, -10)):
        ang = radians(a)
        y0, z0 = 6*cos(ang), 38 + 6*sin(ang)
        y1, z1 = 30*cos(ang), 38 + 30*sin(ang)
        ink = BOLD if a == 90 else EDGE
        ext = 8 if a == 90 else 0
        y1, z1 = (32 + ext)*cos(ang), 38 + (32 + ext)*sin(ang)
        s.face([(14, y0, z0), (66, y0, z0), (66, y1, z1), (14, y1, z1)], ink)
        if a == 90:
            for k2, z in enumerate((70, 66, 62)):
                s.line([(20, 0, z), (20 + (30 if k2 else 40), 0, z)], DETAIL)
    s.box(70, -10, 6, 6, 20, 34, 1.5)
    end = drum_x(s, 76, 84, 0, 38, 6)
    circle(s, end, 0, 0, 3, DETAIL)
