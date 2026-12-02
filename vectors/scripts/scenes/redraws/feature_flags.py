from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fz, rrect, seg

DESCRIPTION = "A control panel carries four lever toggle switches with indicator lamps, one lever flipped on."


def draw(s):
    W, D = 120, 56
    s.box(0, 0, 0, W, D, 10, 3)
    top = fz(0, 0, 10)
    rrect(s, top, 4, 4, W - 8, D - 8, 2, DETAIL)
    for k in range(4):
        x = 18 + k*28
        s.box(x - 7, 18, 10, 14, 20, 3, 2)
        circle(s, top, x, 46, 2.4, BOLD if k == 2 else DETAIL)
        seg(s, top, (x - 6, 10), (x + 6, 10))
        on = k == 2
        tip = (x, 22 if on else 34, 28)
        s.tube([(x, 28, 13), tip], 1.6, BOLD if on else EDGE)
        s.disk(tip[0], tip[1], tip[2] - 1, 2.6, 2.6, 3, ink=BOLD if on else EDGE)
        s.disk(x, 28, 13, 4, 4, 2)
