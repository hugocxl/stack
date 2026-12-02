from math import cos, radians, sin

from scenes.redraws._s3 import BOLD, DETAIL, EDGE, panel

DESCRIPTION = "A sidewalk A-frame sign with a clock face and a row of hour bars stands outside the gallery."


def draw(s):
    back = lambda u, v: (u, -4 + v*.2079, v*.9781)
    panel(s, back, 70, 96, 2, 2, back=(0, -1, 0))
    face = lambda u, v: (u, 36 - v*.2079, v*.9781)
    s.face([face(u, v) for u, v in [(0, 0), (70, 0), (70, 96), (0, 96)]], EDGE)
    s.line([face(u, v) for u, v in [(4, 4), (66, 4), (66, 92), (4, 92), (4, 4)]], DETAIL)
    s.line([face(35 + 18*cos(radians(a)), 66 + 18*sin(radians(a))) for a in range(0, 361, 5)], EDGE)
    for k in range(12):
        a = radians(90 - k*30)
        s.line([face(35 + 14*cos(a), 66 + 14*sin(a)), face(35 + 16*cos(a), 66 + 16*sin(a))], DETAIL)
    s.line([face(35, 66), face(35, 78)], BOLD)
    s.line([face(35, 66), face(44, 62)], BOLD)
    for k, w in enumerate((44, 44, 44, 30)):
        s.line([face(13, 38 - k*8), face(13 + w, 38 - k*8)], BOLD if k == 1 else DETAIL)
    s.box(-2, 11, 93, 74, 10, 4, 1)
