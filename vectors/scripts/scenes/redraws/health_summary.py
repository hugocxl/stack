from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, post, rrect, seg, wheel

DESCRIPTION = "A bedside patient monitor on a wheeled pole shows a heart trace, a pulse row and a vitals column."


def draw(s):
    for x, y in ((-20, 0), (20, 0), (0, -20), (0, 20)):
        s.disk(x, y, 0, 3, 3, 4)
    s.box(-22, -2, 4, 44, 4, 3, .6)
    s.box(-2, -22, 4, 4, 44, 3, .6)
    post(s, 0, 0, 7, 70, 2.6)
    W, H = 90, 64
    s.box(-W/2, -12, 70, W, 14, H, 4)
    f = fy(-W/2, 2, 70)
    rrect(s, f, 5, 5, W - 10, H - 10, 2, EDGE)
    s.line([f(10, 44), f(26, 44), f(30, 54), f(34, 32), f(38, 46), f(56, 44)], BOLD)
    s.line([f(10, 28), f(20, 28), f(24, 34), f(28, 24), f(32, 28), f(56, 28)], DETAIL)
    for v in (48, 36, 22, 12):
        seg(s, f, (64, v), (80, v))
    for k in range(4):
        circle(s, f, 12 + k*10, 13, 2.2, DETAIL)
    s.box(-10, -12, 70 + H, 20, 8, 6, 2)
