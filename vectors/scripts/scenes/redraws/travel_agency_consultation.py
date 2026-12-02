from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, front, top, turned

DESCRIPTION = "A desk globe on a curved stand sits on a travel agent's counter beside a folded brochure."


def draw(s):
    s.box(0, 0, 0, 140, 64, 50, 3)
    face = front(s, 0, 64, 0)
    face.rect(6, 6, 128, 36, 2, DETAIL)
    face.line([(70, 6), (70, 42)], DETAIL)
    for x in (36, 104):
        face.rect(x - 7, 22, 14, 3, 1.5, DETAIL)
    brochure = top(s, 92, 54, 50)
    brochure.plate([(0, 0), (40, 0), (40, 28), (0, 28)], 1.2)
    brochure.line([(20, 0), (20, 28)], DETAIL)
    brochure.rules(24, 22, [12, 10, 12], 5)
    cx, cy, base = 46, 30, 50
    turned(s, [(16, 0), (16, 3), (10, 5), (3, 7), (2.4, 16), (.01, 16)], cx, cy, base)
    R, c = 30, base + 50
    arm = front(s, cx, cy, c)
    arm.line(arc_pts(0, 0, R + 4, 200, 340, 30), EDGE)
    turned(s, [(.01, -R), (R*.5, -R*.866), (R*.866, -R*.5), (R, 0), (R*.866, R*.5), (R*.5, R*.866), (.01, R)], cx, cy, c)
    s.ellipse(cx, cy, c, R, R, DETAIL, -45, 135)
    s.ellipse(cx, cy, c + R*.5, R*.866, R*.866, GUIDE, -45, 135)
    s.ellipse(cx, cy, c - R*.5, R*.866, R*.866, GUIDE, -45, 135)
    meridian = front(s, cx, cy, c)
    meridian.line(arc_pts(0, 0, R, -90, 90, 30), DETAIL)
    land = front(s, cx, cy + R*.6, c)
    land.loop([(-8, 6), (2, 14), (12, 8), (10, -4), (0, -12), (-6, -4)], BOLD)
    arm.line(arc_pts(0, 0, R + 4, 340, 380, 10), EDGE)
