from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, front, line, rrect, side

DESCRIPTION = "A gabled school with a bell in its rooftop belfry stands with both entrance doors swung fully open above its front steps."


def draw(s):
    W, D, H = 108, 48, 55
    s.box(0, 0, 0, W, D, H, 1)
    f = front(0, D, 0)
    # Gable front with the open entrance.
    s.face([(0, D, H), (W, D, H), (W/2, D, H + 27)], EDGE)
    s.face([(37, D, 1), (71, D, 1), (71, D, 36), (37, D, 36)], DETAIL)
    s.face([(37, D - 6, 1), (71, D - 6, 1), (71, D - 6, 30), (37, D - 6, 30)], DETAIL)
    for x in (8, 80):
        rrect(s, f, x, 22, 20, 24, 1, EDGE)
        line(s, f, [(x + 10, 22), (x + 10, 46)])
        line(s, f, [(x, 34), (x + 20, 34)])
        line(s, f, [(x - 2, 21), (x + 22, 21)], EDGE)
    sd = side(W, D, 0)
    for u in (8, 28):
        rrect(s, sd, u, 22, 12, 22, 1, EDGE)
        line(s, sd, [(u + 6, 22), (u + 6, 44)])
    line(s, f, [(46, H - 2), (62, H - 2)], EDGE)
    # Roof planes, each tilted about the y axis.
    s.face([(-4, -4, H), (W/2, -4, H + 30), (W/2, D + 4, H + 30), (-4, D + 4, H)])
    s.face([(W/2, -4, H + 30), (W + 4, -4, H), (W + 4, D + 4, H), (W/2, D + 4, H + 30)])
    for k in (1, 2, 3):
        z = H + 30*k/4
        s.line([(W/2 + (W/2 + 4)*(1 - k/4), -4, z), (W/2 + (W/2 + 4)*(1 - k/4), D + 4, z)], DETAIL)
    # Belfry on the ridge with the bell inside.
    s.box(W/2 - 8, D/2 - 8, H + 28, 16, 16, 3, 1)
    for x, y in ((W/2 - 7, D/2 - 7), (W/2 + 5, D/2 - 7), (W/2 + 5, D/2 + 5), (W/2 - 7, D/2 + 5)):
        s.box(x, y, H + 31, 2, 2, 14, .5)
    bell = front(W/2, D/2, H + 33)
    s.face([bell.at(u, v) for u, v in ((-4, 0), (4, 0), (3, 2), (2.5, 7), (0, 9), (-2.5, 7), (-3, 2))], BOLD)
    s.face([(W/2 - 10, D/2 - 10, H + 45), (W/2, D/2 - 10, H + 52), (W/2, D/2 + 10, H + 52), (W/2 - 10, D/2 + 10, H + 45)])
    s.face([(W/2, D/2 - 10, H + 52), (W/2 + 10, D/2 - 10, H + 45), (W/2 + 10, D/2 + 10, H + 45), (W/2, D/2 + 10, H + 52)])
    # Steps and the two door leaves swung out to 90 degrees.
    s.box(31, D, 0, 46, 10, 2, 1)
    s.box(34, D, 2, 40, 6, 2, 1)
    for hinge in (37, 71):
        s.face([(hinge, D, 2), (hinge, D + 17, 2), (hinge, D + 17, 36), (hinge, D, 36)], EDGE)
        leaf = side(hinge, D + 17, 2)
        rrect(s, leaf, 3, 4, 11, 13, 1, DETAIL)
        rrect(s, leaf, 3, 20, 11, 11, 1, DETAIL)
        line(s, leaf, [(14, 15), (14, 19)], EDGE)
