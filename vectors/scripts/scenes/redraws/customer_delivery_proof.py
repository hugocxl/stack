from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import front, line, plate, rrect

DESCRIPTION = "A taped parcel waits on the step of a front door, with a check badge confirming the delivery."


def draw(s):
    # The house wall with its door, standing on the x-z plane.
    s.box(14, -14, 0, 84, 10, 90, 1)
    wall = front(0, -4, 0)
    plate(s, front(30, -4, 6), 0, 0, 38, 74, 2.5, 1.5, EDGE)
    door = front(30, -1.5, 6)
    for v in (8, 40):
        rrect(s, door, 6, v, 26, 26, 1.5, DETAIL)
    s.disk(62, -1.4, 40, 1.6, 1.6, 0, EDGE)
    s.tube([(62, -1.5, 40), (62, 1.5, 40)], 1.2)
    # Doorstep and mat.
    s.box(22, -4, 0, 54, 22, 6, 1.5)
    s.box(30, 2, 6, 38, 14, .8, 1, DETAIL)
    # The parcel.
    s.box(44, 2, 6.8, 28, 20, 18, 1.2, BOLD)
    s.line([(58, 2, 24.8), (58, 22, 24.8), (58, 22, 6.8)], DETAIL)
    badge(s, "check", 84, -1, 60, 10)
