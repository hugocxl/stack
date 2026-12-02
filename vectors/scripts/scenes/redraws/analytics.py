from scenes.redraws._s0 import BOLD, EDGE, draw_on, xy, DETAIL

DESCRIPTION = "Three rows of raised bars stand on a measuring plate, one bar in the front row reaching highest."

HEIGHTS = ((18, 30, 24, 40, 34), (26, 20, 36, 28, 46), (14, 24, 32, 22, 58))


def draw(s):
    s.box(0, 0, 0, 120, 82, 6, 5)
    top = xy(0, 0, 6)
    for k in range(1, 6):
        draw_on(s, top, [(4, 0 + k*0 + 2), (4, 2)], DETAIL)
    for j, row in enumerate(HEIGHTS):
        draw_on(s, top, [(6, 14 + 26*j + 16), (114, 14 + 26*j + 16)], DETAIL)
        for i, h in enumerate(row):
            focal = (i, j) == (4, 2)
            s.box(10 + 21*i, 10 + 26*j, 6, 14, 14, h, 2, BOLD if focal else EDGE)
