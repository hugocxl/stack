from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE

DESCRIPTION = "A dashed three-dimensional enclosure surrounds a single database cylinder built from three banded platters with status lights."


def database(s, x, y, z, r=34, ink=EDGE):
    from scenes.redraws._s9 import cylinder
    for k in range(3):
        cylinder(s, x, y, z + k*22, r, 20, ink)
        s.ellipse(x, y, z + k*22 + 6, r, r, GUIDE, -45, 135)
        from math import cos, radians, sin
        a = radians(60)
        s.line([(x + r*cos(a), y + r*sin(a), z + k*22 + 10), (x + r*cos(a), y + r*sin(a), z + k*22 + 12)], DETAIL)
        a = radians(70)
        s.line([(x + r*cos(a), y + r*sin(a), z + k*22 + 10), (x + r*cos(a), y + r*sin(a), z + k*22 + 12)], BOLD if k == 2 else DETAIL)
    s.ellipse(x, y, z + 66, r*.5, r*.5, DETAIL)


def draw(s):
    L = 110
    for a, b in (((0, 0, 0), (L, 0, 0)), ((0, 0, 0), (0, L, 0)), ((0, 0, 0), (0, 0, L)), ((L, 0, 0), (L, 0, L)), ((0, L, 0), (0, L, L)), ((0, 0, L), (L, 0, L)), ((0, 0, L), (0, L, L))):
        s.line([a, b], GUIDE, dashed=True)
    database(s, L/2, L/2, 18)
    for a, b in (((L, L, 0), (L, 0, 0)), ((L, L, 0), (0, L, 0)), ((L, L, 0), (L, L, L)), ((L, L, L), (L, 0, L)), ((L, L, L), (0, L, L))):
        s.line([a, b], DETAIL, dashed=True)
