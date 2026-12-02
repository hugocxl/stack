from math import cos, radians, sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, Frame, front, lean

DESCRIPTION = "A bulleted meeting summary stands up out of an open shipping box, a bold share arrow rising above it."


def draw(s):
    W, D, H = 100, 60, 46
    s.box(0, 0, 0, W, D, H, 1.5)
    back = Frame(s, (0, 0, H), (1, 0, 0), (0, -sin(radians(30)), cos(radians(30))))
    back.plate([(0, 0), (W, 0), (W, 26), (0, 26)], 1.2)
    sheet = lean(s, 14, 34, 20, 8)
    sheet.plate([(0, 0), (72, 0), (72, 84), (0, 84)], 1)
    sheet.rect(6, 70, 34, 7, 1.5, EDGE)
    for i in range(5):
        v = 58 - i*9
        sheet.circle(9, v, 1.4, EDGE)
        sheet.line([(14, v), (14 + (46 if i % 2 else 36), v)], DETAIL)
    s.box(0, D - 4, 0, W, 4, H, 1.5)
    fr = Frame(s, (0, D, H), (1, 0, 0), (0, sin(radians(35)), cos(radians(35))))
    fr.plate([(0, 0), (W, 0), (W, 22), (0, 22)], 1.2)
    sd = Frame(s, (W, D, H), (0, -1, 0), (sin(radians(40)), 0, cos(radians(40))))
    sd.plate([(0, 0), (D, 0), (D, 18), (0, 18)], 1.2)
    a = front(s, 50, 30, 120)
    a.raised([(-4, 0), (4, 0), (4, 22), (11, 22), (0, 36), (-11, 22), (-4, 22)], 3, BOLD)
