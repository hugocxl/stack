from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, fz, oval, rrect, seg, turned

DESCRIPTION = "A stethoscope's chest piece rests on top of a server unit, its tubing looping off the edge, the status lamp lit."


def draw(s):
    W, D, H = 120, 70, 26
    s.box(0, 0, 0, W, D, H, 2)
    f = fy(0, D, 0)
    for k in range(14):
        seg(s, f, (6 + k*4, 5), (6 + k*4, H - 5))
    for k in range(3):
        rrect(s, f, 70 + k*11, 8, 8, 8, 1, DETAIL)
    circle(s, f, W - 8, H/2, 2.4, BOLD)
    top = fz(0, 0, H)
    for k in range(6):
        seg(s, top, (10, 10 + k*8), (50, 10 + k*8))
    # Chest piece and tubing.
    s.tube([(78, 36, H + 3), (96, 40, H + 2), (110, 54, H + 2), (W, 64, H), (W + 6, 64, H - 10), (W + 6, 64, H - 26)], 1.8)
    turned(s, [(10, 0), (10, 3), (8, 5), (3, 6), (2, 9)], 70, 32, H, ink=BOLD)
    s.line([(70 + a, 32 + b, H + 3) for a, b in oval(0, 0, 6, 6, count=36)], DETAIL)
