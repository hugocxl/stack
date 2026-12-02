from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fx, fz, oval, rrect, seg, turned

DESCRIPTION = "A thick dictionary lies open on a reading stand, thumb-index tabs cut into its edge and a magnifier on the page."


def draw(s):
    W, D = 64, 90
    s.box(0, 0, 0, 2*W + 6, D, 4, 1.5)
    for x0 in (0, W + 6):
        s.box(x0 + 2, 2, 4, W - 2, D - 4, 14, 1.5)
        page = fz(x0 + 2, 2, 18)
        for col in (0, 1):
            for v in range(8, D - 8, 4):
                seg(s, page, (6 + col*28, v), (26 + col*28 - (v % 12 == 0)*6, v))
    side = fx(2*W + 4, D - 2, 4)
    for k in range(6):
        rrect(s, side, 6 + k*13, 4, 8, 8, 1.2, BOLD if k == 2 else DETAIL)
    s.box(W, 0, 0, 6, D, 20, 2)
    # Magnifier lying on the right page.
    s.disk(W + 36, 40, 18, 16, 16, 2, ink=BOLD)
    s.line([(W + 36 + a, 40 + b, 20) for a, b in oval(0, 0, 13, 13, count=60)], DETAIL)
    s.tube([(W + 36, 56, 19), (W + 36, 82, 19)], 2.6)
