from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, rod_x

DESCRIPTION = "A rolled diploma tied with a ribbon waits for pickup beside its open mailing tube and cap."


def ring_x(s, x, y, z, r, ink=DETAIL, a0=0, a1=360):
    s.line([(x, y + r*cos(radians(a)), z + r*sin(radians(a))) for a in range(a0, a1 + 1, 6)], ink)


def draw(s):
    rod_x(s, -6, 74, -14, 13, 13)
    ring_x(s, 74, -14, 13, 10.5)
    rod_x(s, 84, 96, -14, 13, 14.5)
    ring_x(s, 90, -14, 13, 14.5, DETAIL, -80, 180)
    rod_x(s, 0, 66, 22, 9, 9)
    s.line([(66.05, 22 + (8 - k*.055)*cos(radians(k*9)), 9 + (8 - k*.055)*sin(radians(k*9))) for k in range(120)], EDGE)
    for x in (30, 36):
        ring_x(s, x, 22, 9, 9.3, BOLD, -80, 180)
    s.face([(33, 30, 6), (35, 40, 0), (36, 36, 2), (39, 41, 0), (37, 31, 5)], BOLD)
    s.face([(33, 30, 9), (28, 37, 14), (31, 39, 11), (35, 38, 9), (36, 31, 9)], BOLD)
