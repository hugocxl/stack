from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, circle, fy, rrect, seg

DESCRIPTION = "A bench oscilloscope shows three flashes as spikes on its graticule, the tallest crossing a dashed threshold line."


def draw(s):
    W, D, H = 130, 70, 70
    s.box(0, 0, 0, W, D, H, 3)
    s.box(10, -6, 10, W - 20, 6, H - 20, 2)
    f = fy(0, D, 0)
    rrect(s, f, 6, 8, 74, 56, 2, EDGE)
    for k in range(1, 8):
        seg(s, f, (6 + k*9.25, 10), (6 + k*9.25, 62), GUIDE)
    for k in range(1, 6):
        seg(s, f, (8, 8 + k*9.33), (78, 8 + k*9.33), GUIDE)
    s.line([f(8, 44), f(78, 44)], DETAIL, dashed=True)
    trace = [(8, 20), (18, 20), (21, 34), (24, 20), (38, 20), (41, 52), (44, 20), (58, 20), (61, 38), (64, 20), (78, 20)]
    s.line([f(u, v) for u, v in trace], BOLD)
    for j in range(3):
        for i in range(3):
            circle(s, f, 92 + i*13, 52 - j*14, 4, EDGE)
            s.line([f(92 + i*13, 52 - j*14), f(92 + i*13, 55 - j*14)], DETAIL)
    for i in range(3):
        circle(s, f, 92 + i*13, 12, 2.4, DETAIL)
    for x in (6, W - 16):
        s.box(x, D - 10, -4, 10, 8, 4, 1)
