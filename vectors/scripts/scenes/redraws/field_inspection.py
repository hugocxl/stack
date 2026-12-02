from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, keys, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A rugged handheld terminal sits on a folding tripod beside the survey stake it records."


def draw(s):
    # The survey stake with its flag, behind the tripod.
    s.box(80, -10, 0, 3, 3, 46, .5)
    flag = left_face(83, -8.5, 34)
    panel(s, flag, 18, 11, .6, .5, ink=EDGE)
    seg(s, flag, (3, 5.5), (14, 5.5))
    # Tripod: three legs meeting under a head.
    top = (30, 10, 48)
    for foot in ((10, 0, 0), (52, 2, 0), (28, 34, 0)):
        s.tube([top, foot], 1.3)
    s.box(25, 5, 46, 10, 10, 5, 1.5)
    # The terminal clamped upright on the head, screen toward +y.
    s.box(12, 6, 52, 36, 8, 56, 4)
    face = fy(12, 14, 52)
    rrect(s, face, 4, 22, 28, 28, 2, EDGE)
    rrect(s, face, 6, 24, 24, 24, 1.2, DETAIL)
    s.line([face(9, 30), face(15, 37), face(20, 33), face(27, 42)], BOLD)
    keys(s, face, 4, 3, 5, 4, 5.6, 4, 1.8)
    for z in (52, 104):
        s.box(10, 5, z, 40, 10, 4, 2)
    s.line([(48, 8, 108), (48, 8, 120)], DETAIL)
