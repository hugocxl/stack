from scenes.redraws._s8 import moon, BOLD, DETAIL, EDGE, GUIDE, arc_pts, watch

DESCRIPTION = "A smartwatch on its banded strap shows a crescent moon above a stepped overnight sleep timeline."


def draw(s):
    g = watch(s, 0, 0, 0, 48, 56)
    moon(g, 20, 36, 7, BOLD)
    g.line([(4, 22), (10, 22), (10, 14), (18, 14), (18, 8), (26, 8), (26, 18), (32, 18), (32, 12), (36, 12)], EDGE)
