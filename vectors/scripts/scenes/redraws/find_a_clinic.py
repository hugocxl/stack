from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s3 import fx, fy, rrect, seg

DESCRIPTION = "A low clinic building with a cross on its front sits on a block relief, reached by three dashed walking routes."


def medical_cross(face, u, v, radius, ink=EDGE):
    arm = radius / 3
    outline = [(-arm, radius), (arm, radius), (arm, arm), (radius, arm),
               (radius, -arm), (arm, -arm), (arm, -radius), (-arm, -radius),
               (-arm, -arm), (-radius, -arm), (-radius, arm), (-arm, arm)]
    face.outline([(u + x, v + y) for x, y in outline], ink)


class _Face:
    def __init__(self, s, at):
        self.s, self.at = s, at

    def outline(self, points, ink):
        self.s.line([self.at(u, v) for u, v in points + points[:1]], ink)


def draw(s):
    s.box(0, 0, 0, 130, 100, 4, 3)
    # Neighbouring blocks.
    for x, y, w, d, h in ((6, 6, 26, 22, 14), (40, 6, 22, 22, 22), (6, 62, 22, 30, 10), (100, 6, 24, 30, 18)):
        s.box(x, y, 4, w, d, h, 1)
        f = fy(x, y + d, 4)
        for k in range(1, w // 7):
            seg(s, f, (k*7, 3), (k*7, h - 3), DETAIL)
    # Three walking routes converge on the clinic entrance.
    for path in ([(0, 45, 4), (60, 45, 4), (60, 58, 4)], [(70, 0, 4), (70, 58, 4)], [(130, 72, 4), (90, 72, 4), (80, 62, 4)]):
        s.line(path, GUIDE, dashed=True)
    s.box(52, 34, 4, 46, 24, 20, 1.5, ink=BOLD)
    s.box(50, 32, 24, 50, 28, 3, 1)
    front = fy(52, 58, 4)
    rrect(s, front, 18, 0, 10, 14, .8, EDGE)
    for u in (4, 34):
        rrect(s, front, u, 6, 8, 7, .6, DETAIL)
    side = fx(98, 58, 4)
    for u in (4, 15):
        rrect(s, side, u, 6, 6, 7, .6, DETAIL)
    s.box(66, 44, 27, 18, 4, 14, .8)
    medical_cross(_Face(s, fy(75, 48, 34)), 0, 0, 5.5, BOLD)
