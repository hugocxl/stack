from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fx, fy, seg, tilt
from scenes.redraws._sf import plate

DESCRIPTION = "A slatted wooden crate has its lid pried up at one end by a crowbar, light slipping out of the gap."


def draw(s):
    W, D, H = 110, 66, 50
    s.box(0, 0, 0, W, D, H, 1)
    f = fy(0, D, 0)
    for v in (16, 33):
        seg(s, f, (2, v), (W - 2, v), EDGE)
    for u in (4, W - 4):
        seg(s, f, (u, 2), (u, H - 2))
    s.line([f(6, 4), f(W - 6, H - 4)], DETAIL)
    side = fx(W, D, 0)
    for v in (16, 33):
        seg(s, side, (2, v), (D - 2, v), EDGE)
    s.line([(W, D - 4, 4), (W, 4, H - 4)], DETAIL)
    # Light slips out of the gap at the near end, under the lid.
    for k in range(5):
        y = 8 + k*12
        s.line([(W + 3, y, H + 3), (W + 26, y + (k - 2)*7, H + 1)], GUIDE)
    # The lid hinges at the far end (x = 0) and lifts at the near end.
    lid = lambda u, v: (u*.985, v, H + 1 + u*.17)
    plate(s, lid, [(0, -2), (W + 2, -2), (W + 2, D + 2), (0, D + 2)], 2.4, (0, 0, 1))
    for v in (20, 44):
        s.line([lid(2, v), lid(W, v)], DETAIL)
    # A crowbar wedged under the lid's near edge, along the front face.
    s.tube([(W - 4, D + 2, H + 6), (W - 46, D + 2, H + 34)], 2, BOLD)
    s.tube([(W - 4, D + 2, H + 6), (W + 2, D + 2, H + 10)], 2, BOLD)
