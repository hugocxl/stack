from scenes.redraws._kit import badge, coin
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, fz, oval, rrect, seg

DESCRIPTION = "A rugged camera with a large lens and lens hood carries an upload badge."


def draw(s):
    W, D, H = 76, 30, 46
    s.box(0, 0, 0, W, D, H, 4)
    s.box(10, 4, H, 22, 22, 10, 2)
    s.box(46, 6, H, 14, 14, 4, 4)
    s.box(4, 2, H, 6, 6, 3, 2)
    top = fz(0, 0, H)
    seg(s, top, (40, 22), (66, 22))
    front = fy(0, D, 0)
    rrect(s, front, 4, 4, 14, 38, 3, DETAIL)
    for v in (10, 16, 22, 28, 34):
        seg(s, front, (6, v), (16, v))
    rrect(s, front, W - 16, H - 12, 10, 6, 1.5, DETAIL)
    # The lens: stacked rings along +y.
    cx, cz = 44, 22
    for y, r, h in ((D, 16, 6), (D + 6, 14, 10), (D + 16, 15.5, 5)):
        coin(s, cx, y + h, cz, r, depth=h)
    for r in (12, 8):
        s.line([(cx + a, D + 21.02, cz + b) for a, b in oval(0, 0, r, r, count=48)], BOLD if r == 8 else DETAIL)
    badge(s, "up", W + 2, D + 4, H + 6, 11)
