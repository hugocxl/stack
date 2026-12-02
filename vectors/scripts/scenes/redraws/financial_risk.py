from scenes.redraws._kit import warning
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, coins, fy, post, seg

DESCRIPTION = "A tilting balance beam loaded with a coin stack rests on a stop block, held by a counterweight at its other end."


def draw(s):
    s.box(0, 0, 0, 130, 36, 6, 2)
    # The fulcrum: a wedge block in the middle.
    s.face([(56, 36, 6), (74, 36, 6), (65, 36, 30)], EDGE)
    s.face([(74, 36, 6), (74, 0, 6), (65, 0, 30), (65, 36, 30)], EDGE)
    # Stop block under the low end.
    s.box(108, 8, 6, 16, 20, 10, 1.5, ink=BOLD)
    # The beam tilts about the y axis: low at +x, high at -x.
    def beam(t, dz=0):
        return 4 + t*124, 30 + (16 - 30)*t + dz
    x0, z0 = beam(0)
    x1, z1 = beam(1)
    s.face([(x0, 36, z0), (x1, 36, z1), (x1, 36, z1 + 4), (x0, 36, z0 + 4)], EDGE)
    s.face([(x0, 6, z0 + 4), (x0, 36, z0 + 4), (x1, 36, z1 + 4), (x1, 6, z1 + 4)], EDGE)
    s.face([(x1, 6, z1), (x1, 36, z1), (x1, 36, z1 + 4), (x1, 6, z1 + 4)], EDGE)
    # Counterweight at the high end, coins at the low end.
    xc, zc = beam(.08)
    s.box(xc - 6, 10, zc + 4, 16, 16, 14, 2)
    xl, zl = beam(.86)
    coins(s, xl, 21, zl + 4, 9, 7, ink=EDGE)
    warning(s, 30, 44, 6, 22)
