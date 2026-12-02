from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, keycaps, loop, portrait, rounded, xy, xz

DESCRIPTION = "A visitor pass slides out of the slot of a pass dispenser, an outward arrow badge at its edge."


def draw(s):
    s.box(0, 0, 0, 64, 42, 84, 6)
    front = xz(0, 42, 0)
    draw_on(s, front, loop(rounded(8, 50, 48, 26, 3)), EDGE)
    draw_on(s, front, [(14, 68), (36, 68)], DETAIL)
    draw_on(s, front, [(14, 62), (44, 62)], DETAIL)
    draw_on(s, front, loop(rounded(10, 24, 44, 6, 3)), EDGE)
    for k in range(3):
        draw_on(s, front, circle(20 + 12*k, 40, 2.4, n=18), DETAIL)
    s.box(8, 8, 84, 48, 26, 3, 3)
    s.box(14, 30, 26.2, 36, 30, 1.6, 2, BOLD)
    top = xy(14, 30, 27.8)
    portrait(s, top, 10, 18, 6.5)
    draw_on(s, top, loop(rounded(15, 25, 6, 2, 1)), DETAIL)
    draw_on(s, top, [(20, 16), (31, 16)], DETAIL)
    draw_on(s, top, [(20, 11), (28, 11)], DETAIL)
    badge(s, "arrow", 64, 60, 18, 8)
