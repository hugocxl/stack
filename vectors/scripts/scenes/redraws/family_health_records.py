from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg
from scenes.redraws.find_a_clinic import _Face, medical_cross

DESCRIPTION = "An open archive box marked with a medical cross holds a row of tabbed family record folders."


def draw(s):
    W, D, H = 66, 90, 40
    s.box(0, 0, 0, W, D, H, 1.5)
    s.line([(2, D - 2, H), (W - 2, D - 2, H), (W - 2, 2, H)], DETAIL)
    for k, y in enumerate(range(10, D - 6, 9)):
        ink = BOLD if k == 4 else EDGE
        top = H + (12 if k == 4 else 4)
        s.face([(4, y, H - 6), (W - 4, y, H - 6), (W - 4, y, top), (4, y, top)], ink)
        t0 = 6 + (k*13) % 40
        s.face([(t0, y, top), (t0 + 16, y, top), (t0 + 14, y, top + 5), (t0 + 2, y, top + 5)], ink)
        seg(s, lambda u, v: (u, y + .01, v), (t0 + 4, top + 2.5), (t0 + 12, top + 2.5))
    s.box(-1, D - 4, 0, W + 2, 4, H - 4, 1)
    f = fy(-1, D, 0)
    rrect(s, f, 8, 8, 24, 14, 1.5, DETAIL)
    medical_cross(_Face(s, f), 50, 18, 8, BOLD)
    rrect(s, f, W/2 - 8, H - 12, 16, 4, 2, EDGE)
