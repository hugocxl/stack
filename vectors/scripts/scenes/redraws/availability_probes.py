from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, rounded, xz

DESCRIPTION = "A server tower shows a pulse trace on its round health readout above a column of drive bays."


def draw(s):
    s.box(0, 0, 0, 64, 70, 120, 4)
    front = xz(0, 70, 0)
    draw_on(s, front, circle(32, 96, 15, n=60), EDGE)
    draw_on(s, front, circle(32, 96, 12, n=60), DETAIL)
    draw_on(s, front, [(21, 96), (26, 96), (29, 104), (32, 88), (35, 100), (37, 96), (43, 96)], BOLD)
    for k in range(5):
        v = 10 + 13*k
        draw_on(s, front, loop(rounded(8, v, 48, 10, 1.5)), EDGE)
        draw_on(s, front, [(12, v + 5), (30, v + 5)], DETAIL)
        draw_on(s, front, circle(50, v + 5, 1.2, n=10), BOLD if k == 0 else DETAIL)
    for k in range(8):
        draw_on(s, front, [(10 + 6*k, 76), (10 + 6*k, 80)], DETAIL)
