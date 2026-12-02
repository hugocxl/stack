from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fx, fy, seg
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "A wall section cut open between its studs shows insulation batts, with a tape measure pulled across one bay."


def draw(s):
    W, H, T = 120, 90, 14
    s.box(0, 0, 0, W, 3, H, .5)
    for x in (0, 38, 76, W - 4):
        s.box(x, 3, 0, 4, T, H, .4)
    for x0 in (4, 42):
        s.box(x0, 4, 0, 34, T - 2, H, 1.5)
        f = fy(x0, 4 + T - 2, 0)
        for v in range(6, H, 10):
            s.line([f(2, v), f(8, v + 4), f(16, v), f(24, v + 4), f(32, v)], DETAIL)
    s.box(0, 3, H, W, T, 4, .4)
    s.box(0, 3, -4, W, T, 4, .4)
    # Tape measure: a case on the stud and the blade across the empty bay.
    s.face([(80, T + 3.2, 40), (116, T + 3.2, 40), (116, T + 3.2, 46), (80, T + 3.2, 46)], BOLD)
    for k in range(12):
        s.line([(80 + k*3, T + 3.3, 46), (80 + k*3, T + 3.3, 44 - (k % 4 == 0)*2)], DETAIL)
    s.box(66, T + 2, 32, 14, 8, 20, 3)
