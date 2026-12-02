from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, rrect, seg

DESCRIPTION = "An open server rack holds a primary unit and an identical standby unit lit and ready directly below it."


def unit(s, x, y, z, w, d, ink=EDGE, live=True):
    s.box(x, y, z, w, d, 14, 1, ink=ink)
    f = fy(x, y + d, z)
    for k in range(9):
        seg(s, f, (6 + k*3, 3), (6 + k*3, 11))
    for k in range(4):
        rrect(s, f, 40 + k*7, 4, 5, 5, .6, DETAIL)
    circle(s, f, w - 8, 7, 1.8, BOLD if live else DETAIL)
    circle(s, f, w - 14, 7, 1.8, DETAIL)


def draw(s):
    W, D, H = 84, 60, 110
    s.box(0, 0, 0, W, 4, H, .6)
    s.box(0, 0, 0, 4, D, H, .6)
    s.box(0, 0, 0, W, D, 6, 1)
    unit(s, 6, 4, 64, W - 12, D - 8)
    for z in (30, 46):
        s.box(6, 4, z, W - 12, D - 8, 14, 1)
        rrect(s, fy(6, D - 4, z), 4, 4, W - 20, 6, 1, DETAIL)
    unit(s, 6, 4, 82, W - 12, D - 8)
    unit(s, 6, 4, 12, W - 12, D - 8, BOLD)
    s.box(0, 0, H, W, D, 5, 1)
    for x in (W - 4,):
        s.box(x, D - 4, 0, 4, 4, H, .5)
    s.box(0, D - 4, 0, 4, 4, H, .5)
    for z in range(12, H, 6):
        s.line([(W, D - 2, z), (W, D - 2, z + 1)], DETAIL)
