from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, slab
from math import cos, radians, sin

DESCRIPTION = "A gift box with a ribbon stands open with its lid set down beside it, a thick star rising out of it as the release's headline feature."


def draw(s):
    s.box(0, 0, 0, 70, 60, 40, 2)
    s.box(31, 0, 0, 8, 60, 40.2, .5, DETAIL)
    s.line([(35, 60, 0), (35, 60, 40)], DETAIL)
    s.line([(70, 26, 0), (70, 26, 40), (70, 34, 40), (70, 34, 0)], DETAIL)
    star = [((26 if i % 2 == 0 else 11)*cos(radians(90 + 36*i)), (26 if i % 2 == 0 else 11)*sin(radians(90 + 36*i)))
            for i in range(10)]
    slab(s, front(35, 34, 66), star, 6, BOLD)
    s.line([(35, 30, 40), (35, 30, 52)], DETAIL)
    # The lid set down on the floor beside the box.
    s.box(82, -2, 0, 74, 64, 9, 2)
    s.box(115, -2, 0, 8, 64, 9.2, .5, DETAIL)
    s.box(82, 26, 0, 74, 8, 9.2, .5, DETAIL)
