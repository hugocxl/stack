from scenes.redraws._kit import badge
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg
from scenes.redraws.find_a_clinic import _Face, medical_cross

DESCRIPTION = "A medical records box with one folder lifted out above it carries a download badge."


def draw(s):
    W, D, H = 66, 80, 36
    s.box(0, 0, 0, W, D, H, 1.5)
    for k, y in enumerate(range(10, D - 6, 9)):
        s.face([(4, y, H - 6), (W - 4, y, H - 6), (W - 4, y, H + 4), (4, y, H + 4)], EDGE)
    s.box(-1, D - 4, 0, W + 2, 4, H - 4, 1)
    f = fy(-1, D, 0)
    medical_cross(_Face(s, f), W/2, 16, 8, EDGE)
    # The lifted folder.
    y = 46
    s.face([(4, y, 56), (W - 4, y, 56), (W - 4, y, 96), (4, y, 96)], BOLD)
    s.face([(10, y, 96), (30, y, 96), (28, y, 102), (12, y, 102)], BOLD)
    for v in (88, 82, 76):
        s.line([(12, y + .01, v), (W - 14, y + .01, v)], DETAIL)
    badge(s, "down", W + 6, D, 30, 12)
