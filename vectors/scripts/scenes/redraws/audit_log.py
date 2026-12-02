from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, rounded, slab, tube, xy, xz

DESCRIPTION = "A punch clock records each completed step as a punched mark down a time card standing in its rack beside it."


def draw(s):
    s.box(0, 0, 0, 64, 40, 70, 4)
    front = xz(0, 40, 0)
    draw_on(s, front, circle(32, 48, 15, n=60), EDGE)
    for k in range(12):
        from math import cos, radians, sin
        a = radians(30*k)
        draw_on(s, front, [(32 + 12*cos(a), 48 + 12*sin(a)), (32 + 13.6*cos(a), 48 + 13.6*sin(a))], DETAIL)
    draw_on(s, front, [(32, 48), (32, 58), (32, 48), (39, 44)], EDGE)
    draw_on(s, front, loop(rounded(18, 14, 28, 6, 2)), BOLD)
    s.box(76, 0, 0, 34, 14, 76, 2)
    card = slab(s, xz(80, 16, 18), rounded(0, 0, 26, 62, 1.5), 1)
    for k in range(9):
        draw_on(s, card, [(3, 54 - 6*k), (12, 54 - 6*k)], DETAIL)
        if k < 6:
            draw_on(s, card, loop(rounded(15, 52.6 - 6*k, 7, 2.8, 1)), BOLD if k == 5 else EDGE)
