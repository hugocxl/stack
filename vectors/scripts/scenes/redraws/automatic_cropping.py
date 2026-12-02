from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, draw_on, loop, plane, rounded, tube, xy

DESCRIPTION = "A paper trimmer's blade arm swings down along its ruled edge to crop a photo laid square against the guide."


def draw(s):
    s.box(0, 0, 0, 130, 90, 6, 3)
    top = xy(0, 0, 6)
    for k in range(1, 12):
        draw_on(s, top, [(k*10, 84), (k*10, 88 - (3 if k % 2 else 5))], DETAIL)
    for k in range(1, 8):
        draw_on(s, top, [(126, k*10), (128 - (3 if k % 2 else 5), k*10)], DETAIL)
    s.box(0, 0, 6, 130, 5, 4, 1)
    s.box(20, 14, 6, 80, 60, 1, 1)
    photo = xy(20, 14, 7)
    draw_on(s, photo, loop(rounded(4, 4, 72, 52, 1)), DETAIL)
    draw_on(s, photo, [(6, 50), (28, 26), (40, 36), (56, 18), (74, 44)], EDGE)
    draw_on(s, photo, [(80, -6), (80, 66)], GUIDE)
    s.line([(100, 14, 7.2), (100, 74, 7.2)], BOLD)
    s.box(116, 4, 6, 10, 10, 10, 2)
    arm = plane((121, 9, 16), (0, .8, .6), (1, 0, 0))
    tube(s, [(121, 9, 16), (121, 76, 66)], 3, BOLD)
    tube(s, [(121, 76, 66), (121, 86, 74)], 4.4)
