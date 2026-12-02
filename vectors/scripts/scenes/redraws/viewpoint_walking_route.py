from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, accordion, route

DESCRIPTION = "A folded trail map lies open with a dotted walking route climbing contour lines to a lookout marked by a panorama pictogram."


def draw(s):
    frames, at = accordion(s, 0, 0, 0, 4, 40, 100, 8)
    for k, r in enumerate((14, 24, 34)):
        route(at, [(120 + r*.9, 72), (120, 72 + r*.5), (120 - r, 72), (120, 72 - r*.6), (120 + r*.9, 72)], GUIDE)
    route(at, [(10, 14), (34, 26), (58, 22), (80, 44), (100, 52), (118, 70)], BOLD, dashed=True)
    f, (u, v) = at(10, 14)
    f.circle(u, v, 3, EDGE)
    f, (u, v) = at(122, 74)
    f.circle(u, v, 9, BOLD)
    f.line([(u - 6, v - 2), (u - 2, v + 3), (u + 1, v), (u + 3, v + 2), (u + 6, v - 2)], BOLD)
