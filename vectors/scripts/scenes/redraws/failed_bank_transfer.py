from scenes.redraws._kit import badge
from scenes.redraws._s3 import DETAIL, EDGE, fy, post, seg

DESCRIPTION = "A columned bank building with a pediment roof carries an x badge on its steps."


def draw(s):
    W, D = 96, 54
    s.box(-6, -6, 0, W + 12, D + 12, 4, 1)
    s.box(-3, -3, 4, W + 6, D + 6, 4, 1)
    s.box(0, 0, 8, W, D - 12, 46, 1)
    door = fy(0, D - 12, 8)
    s.line([door(40, 0), door(40, 24), door(56, 24), door(56, 0)], DETAIL)
    seg(s, door, (48, 0), (48, 24))
    for k in range(6):
        x = 8 + k*16
        post(s, x, D - 5, 8, 42, 3.4)
        s.box(x - 4.5, D - 9.5, 8, 9, 9, 2, .6)
        s.box(x - 4.5, D - 9.5, 48, 9, 9, 2, .6)
    s.box(-2, -2, 50, W + 4, D + 4, 6, 1)
    # The pediment: a gable roof over the full depth, its triangle facing +y.
    s.face([(-2, D + 2, 56), (W/2, D + 2, 74), (W/2, -2, 74), (-2, -2, 56)], EDGE)
    s.face([(W + 2, -2, 56), (W + 2, D + 2, 56), (W/2, D + 2, 74), (W/2, -2, 74)], EDGE)
    s.face([(-2, D + 2, 56), (W + 2, D + 2, 56), (W/2, D + 2, 74)], EDGE)
    s.line([(14, D + 2, 59), (W - 14, D + 2, 59), (W/2, D + 2, 70), (14, D + 2, 59)], DETAIL)
    badge(s, "x", W - 2, D + 8, 18, 12)
