from math import sin

from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod, side

DESCRIPTION = "A bench oscilloscope shows a smooth rising trend through a finer noisy signal on its gridded screen, with knobs and probe sockets beside it."


def draw(s):
    W, D, H = 150, 80, 84
    s.box(0, 0, 0, W, D, H, 4)
    for x in (10, W - 20):
        s.box(x, D - 6, -4, 10, 6, 4, 1)
    f = front(s, 0, D, 0)
    scr = f.at(0, 0, 0).raised([(8, 14), (96, 14), (96, 76), (8, 76)], -0.01 + 1, EDGE)
    scr.grid(12, 18, 80, 54, 8, 6, GUIDE)
    scr.line([(12 + t, 30 + t*.38 + 4*sin(t*1.3) + 2*sin(t*3.1)) for t in range(0, 81)], DETAIL)
    scr.line([(12 + t, 30 + t*.38) for t in range(0, 81, 4)], BOLD)
    for i in range(2):
        for j in range(3):
            from geometry import oval
            k = f.at(0, 0, 0).raised(oval(112 + i*18, 64 - j*18, 6, 6, 0, 360, 30)[:-1], 4)
            k.line([(112 + i*18, 64 - j*18), (112 + i*18, 68 - j*18)], DETAIL)
    for x in (112, 130):
        f.circle(x, 10, 3, EDGE)
    rod(s, (112, D, 10), (112, D + 30, 10), 1.6)
