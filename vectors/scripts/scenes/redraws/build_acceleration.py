from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, bolt_badge, draw_on, tube, xy, xz

DESCRIPTION = "Sealed build packages ride fast along a roller conveyor, speed lines trailing the lead package and a lightning-bolt badge above."


def draw(s):
    for x in (6, 150):
        s.box(x - 4, 2, 0, 8, 6, 24, 1)
        s.box(x - 4, 40, 0, 8, 6, 24, 1)
    s.box(0, 0, 24, 160, 4, 6, 1)
    for k in range(16):
        tube(s, [(6 + k*10, 4, 28), (6 + k*10, 44, 28)], 3)
    for x0, ink in ((18, EDGE), (64, EDGE), (110, BOLD)):
        s.box(x0, 8, 31, 34, 32, 26, 2, ink)
        top = xy(x0, 8, 57)
        draw_on(s, top, [(17, 0), (17, 32)], DETAIL)
        front = xz(x0, 40, 31)
        draw_on(s, front, [(8, 16), (5, 13), (8, 10)], ink)
        draw_on(s, front, [(14, 9), (20, 17)], ink)
        draw_on(s, front, [(26, 16), (29, 13), (26, 10)], ink)
    s.box(0, 44, 24, 160, 4, 6, 1)
    for y, length in ((14, 30), (24, 44), (34, 26)):
        s.line([(-length - 10, y, 44), (-10, y, 44)], GUIDE)
    bolt_badge(s, 134, 46, 86, 10)
