from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import ground, line, rrect

DESCRIPTION = "A meal-prep container with three fitted compartments sits open, its lid leaning behind it, with a starred save badge."


def draw(s):
    # Lid leaning against the back on the x-z plane.
    s.box(-2, -10, 0, 104, 5, 64, 6)
    s.box(0, 0, 0, 100, 70, 22, 8)
    s.face([(5, 5, 22), (95, 5, 22), (95, 65, 22), (5, 65, 22)], DETAIL)
    s.box(5, 5, 6, 90, 3, 16, 1, DETAIL)
    s.box(5, 5, 6, 3, 60, 16, 1, DETAIL)
    s.box(5, 5, 4, 90, 60, 2, 4, DETAIL)
    s.box(52, 8, 6, 3, 57, 16, .5)
    s.box(55, 34, 6, 40, 3, 16, .5)
    s.box(10, 18, 6, 36, 38, 8, 8, BOLD)
    s.disk(74, 20, 6, 10, 7, 6, EDGE)
    for x in (64, 72, 80):
        s.box(x, 44, 6, 6, 14, 5, 2, EDGE)
    badge(s, "star", 98, -4, 74, 12)
