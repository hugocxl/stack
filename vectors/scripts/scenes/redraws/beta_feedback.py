from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, dial, draw_on, loop, rounded, tube, xy, xz

DESCRIPTION = "A prototype device sits clamped in a small open test jig beside a handheld meter whose probe touches it."


def draw(s):
    s.box(0, 0, 0, 90, 70, 6, 3)
    for x in (6, 76):
        s.box(x, 10, 6, 8, 50, 18, 1.5)
        tube(s, [(x + 4, 4, 18), (x + 4, 66, 18)], 1.3)
    s.box(22, 16, 6, 46, 38, 16, 4, BOLD)
    top = xy(22, 16, 22)
    draw_on(s, top, loop(rounded(6, 6, 34, 18, 2)), DETAIL)
    draw_on(s, top, circle(14, 30, 2.4, n=16), EDGE)
    draw_on(s, top, circle(28, 30, 2.4, n=16), EDGE)
    s.box(104, 20, 0, 34, 20, 56, 4)
    face = xz(104, 40, 0)
    draw_on(s, face, loop(rounded(5, 32, 24, 18, 2)), DETAIL)
    dial(s, face, 17, 18, 8, 40)
    tube(s, [(110, 40, 4), (82, 60, 4)], 1)
    tube(s, [(82, 60, 4), (62, 46, 22)], 1.4, BOLD)
