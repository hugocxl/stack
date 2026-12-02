from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import glyph
from scenes.redraws._s2 import Plane, line, plate, rows

DESCRIPTION = "A sandwich-board notice stands on the pavement, a bold warning triangle beside the headline above its ruled incident notice."


def draw(s):
    a = radians(14)
    back = Plane((0, -30, 0), (1, 0, 0), (0, sin(a), cos(a)), (0, -cos(a), sin(a)))
    s.face([back.at(0, 0), back.at(80, 0), back.at(80, 100), back.at(0, 100)], EDGE)
    face = Plane((0, 20, 0), (1, 0, 0), (0, -sin(a), cos(a)), (0, cos(a), sin(a)))
    plate(s, face, 0, 0, 80, 100, 3, 3)
    line(s, face, [(6, 8), (74, 8), (74, 92), (6, 92), (6, 8)], DETAIL)
    tri = [(14, 66), (32, 66), (23, 82), (14, 66)]
    line(s, face, tri, BOLD)
    line(s, face, [(23, 77), (23, 71)], BOLD)
    line(s, face, [(23, 68.5), (23, 68)], BOLD)
    line(s, face, [(38, 78), (66, 78)], EDGE)
    line(s, face, [(38, 70), (58, 70)], EDGE)
    rows(s, face, 12, 52, (56, 48, 54, 40, 50), 8)
    s.tube([face.at(2, 60, -3), back.at(2, 60)], .8, DETAIL)
