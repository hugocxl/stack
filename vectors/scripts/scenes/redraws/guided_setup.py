from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, seg

DESCRIPTION = "A guide carriage rides a rail with evenly spaced detents above a component taking shape stage by stage below it."


def draw(s):
    s.box(0, 0, 0, 150, 40, 5, 2)
    for x in (4, 140):
        s.box(x, 2, 5, 6, 8, 80, 1)
    s.box(4, 2, 85, 142, 8, 8, 1)
    f = fy(4, 10, 85)
    for k in range(1, 7):
        seg(s, f, (k*20, 1), (k*20, 7), EDGE)
    # Component stages on the bed.
    for k in range(3):
        x = 22 + k*40
        s.box(x, 14, 5, 26, 20, 6, 1)
        if k >= 1:
            s.box(x + 4, 18, 11, 18, 12, 6, 1)
        if k >= 2:
            s.box(x + 9, 21, 17, 8, 6, 8, 1, ink=BOLD)
    # The carriage sits in the third detent and drops a guide toward the newest part.
    s.box(108, 0, 80, 20, 16, 18, 2, ink=BOLD)
    s.box(114, 8, 50, 8, 8, 30, 1)
    s.line([(118, 24, 50), (118, 24, 28)], GUIDE, dashed=True)
