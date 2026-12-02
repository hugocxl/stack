from scenes.redraws._kit import badge
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fx, fy, rrect, seg, smooth
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "A stout field guide stands upright with an elastic strap and a fern on its cover, beside a download badge."


def draw(s):
    W, T, H = 62, 16, 88
    s.box(0, 0, 0, W, T, H, 2)
    side = fx(W, T, 0)
    for k in range(1, 6):
        seg(s, side, (2, k*H/6), (T - 2, k*H/6))
    cover = fy(0, T, 0)
    rrect(s, cover, 6, 6, W - 12, H - 12, 2, DETAIL)
    s.line([cover(31, 16), cover(31, 70)], BOLD)
    for k in range(6):
        v = 24 + k*8
        span = 16 - k*2
        for sign in (-1, 1):
            s.line([cover(31, v), cover(31 + sign*span*.6, v + 4), cover(31 + sign*span, v + 3)], BOLD)
    s.box(W - 12, -1, -1, 4, T + 2, H + 2, .6)
    badge(s, "down", W + 4, T + 8, 14, 12)
