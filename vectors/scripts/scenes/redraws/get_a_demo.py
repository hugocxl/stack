from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, drum_y, fx, fy, panel, post, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A tabletop projector throws a wireframe cube onto a small screen on a tripod stand."


def draw(s):
    # Screen behind, facing +y.
    post(s, 60, -4, 0, 70, 1.8)
    for x in (44, 76):
        s.line([(60, -4, 6), (x, 2, 0)], EDGE)
    scr = left_face(14, -2, 60)
    panel(s, scr, 92, 62, 1.5, 1)
    rrect(s, scr, 4, 4, 84, 54, .6, DETAIL)
    s.box(10, -6, 120, 100, 6, 4, 2)
    c = lambda u, v: scr(u, v)
    a, b = 46, 30
    s.line([c(a - 12, b - 12), c(a + 6, b - 12), c(a + 6, b + 6), c(a - 12, b + 6), c(a - 12, b - 12)], BOLD)
    s.line([c(a - 6, b - 6), c(a + 12, b - 6), c(a + 12, b + 12), c(a - 6, b + 12), c(a - 6, b - 6)], BOLD)
    for (p, q) in (((-12, -12), (-6, -6)), ((6, -12), (12, -6)), ((6, 6), (12, 12)), ((-12, 6), (-6, 12))):
        s.line([c(a + p[0], b + p[1]), c(a + q[0], b + q[1])], BOLD)
    # Beam guides from the lens to the screen corners.
    lens = (60, 62, 24)
    for p in ((22, -1, 66), (98, -1, 66), (98, -1, 116), (22, -1, 116)):
        s.line([lens, p], GUIDE)
    # Projector on a low table, its lens toward the screen.
    drum_y(s, 62, 74, 60, 24, 6)
    s.box(30, 70, 0, 60, 40, 12, 2)
    s.box(40, 72, 12, 40, 30, 14, 3)
    f = fy(40, 102, 12)
    for k in range(5):
        seg(s, f, (4 + k*3, 3), (4 + k*3, 11))
