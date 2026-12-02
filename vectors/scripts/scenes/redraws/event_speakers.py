from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import Plane, front, plate, rrect, side
from math import cos, radians, sin

DESCRIPTION = "A paneled conference lectern with a sloped reading desk holds a gooseneck microphone aimed at the speaker's place."


def draw(s):
    s.box(-2, -2, 0, 64, 56, 6, 3)
    s.box(10, 8, 6, 40, 38, 70, 2)
    panel = front(10, 46, 6)
    rrect(s, panel, 5, 8, 30, 54, 2, DETAIL)
    rrect(s, panel, 9, 12, 22, 46, 1.5, DETAIL)
    rrect(s, side(50, 46, 6), 5, 8, 28, 54, 2, DETAIL)
    # A reading desk tilted about the x axis: higher at the back, overhanging the body.
    a = radians(10)
    desk = Plane((0, 54, 76), (1, 0, 0), (0, -cos(a), sin(a)), (0, sin(a), cos(a)))
    plate(s, desk, 0, 0, 60, 54, 4, 2)
    s.line([desk.at(4, 5, .05), desk.at(56, 5, .05)], EDGE)
    s.line([desk.at(8, 14, .05), desk.at(40, 14, .05)], DETAIL)
    s.line([desk.at(8, 20, .05), desk.at(32, 20, .05)], DETAIL)
    base = desk.at(48, 46)
    s.disk(base[0], base[1], base[2], 3.5, 3.5, 3)
    neck = [(48, base[1], base[2] + 3), (48, base[1], base[2] + 18), (48, base[1] + 6, base[2] + 26),
            (48, base[1] + 16, base[2] + 28)]
    s.tube(neck, 1.4)
    s.tube([(48, base[1] + 16, base[2] + 28), (48, base[1] + 25, base[2] + 28)], 3, BOLD)
