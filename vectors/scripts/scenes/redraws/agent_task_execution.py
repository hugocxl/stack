from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, sphere, tube, turned, xy, yz

DESCRIPTION = "Three tool heads on a gantry drill, probe and stamp one workpiece while a single threaded control rod advances the steps."


def draw(s):
    s.box(0, 0, 0, 150, 70, 10, 4)
    top = xy(0, 0, 10)
    for k in range(1, 7):
        draw_on(s, top, [(k*21, 6), (k*21, 64)], DETAIL)
    for x in (4, 140):
        s.box(x, 6, 10, 6, 10, 70, 1.5)
    tube(s, [(4, 11, 74), (146, 11, 74)], 2.4)
    s.box(40, 24, 10, 72, 32, 10, 2)
    piece = xy(40, 24, 20)
    for u, v in ((14, 16), (36, 16), (58, 16)):
        draw_on(s, piece, circle(u, v, 3.6, n=20), DETAIL)
    for k, x in enumerate((54, 76, 98)):
        s.box(x - 7, 4, 66, 14, 14, 14, 2)
        ink = BOLD if k == 1 else EDGE
        tube(s, [(x, 11, 66), (x, 11, 36)], 2.2, ink)
        if k == 0:
            turned(s, [(.3, 26), (2.6, 30), (2.6, 36)], x, 11, 0, steps=1)
        elif k == 1:
            sphere(s, x, 11, 32, 3.6, BOLD)
        else:
            s.box(x - 5, 6, 28, 10, 10, 6, 1.5)
    tube(s, [(0, 64, 18), (150, 64, 18)], 2)
    for x in range(6, 150, 6):
        s.line([(x, 66, 16), (x + 3, 66, 20)], DETAIL)
    turned(s, [(7, -4), (7, 4)][:1] + [(7, 4)], 154, 64, 14, steps=1)
    end = yz(158, 64, 18)
    draw_on(s, end, circle(0, 0, 7), EDGE)
