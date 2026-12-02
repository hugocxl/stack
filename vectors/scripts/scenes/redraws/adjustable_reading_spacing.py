from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, leaning, loop, rounded, slab

DESCRIPTION = "An e-reader leans on its stand, its upper paragraph set tight and its lower paragraph opened up by a bold spacing bracket."


def draw(s):
    s.box(10, -30, 0, 60, 40, 4, 4)
    page = slab(s, leaning(0, 6, 4, .32), rounded(0, 0, 80, 108, 7), 4)
    draw_on(s, page, loop(rounded(6, 10, 68, 90, 2.5)), DETAIL)
    for k in range(5):
        draw_on(s, page, [(12, 90 - 4.5*k), (12 + (56 if k < 4 else 34), 90 - 4.5*k)], DETAIL)
    for k in range(4):
        draw_on(s, page, [(12, 60 - 10*k), (12 + (52 if k < 3 else 30), 60 - 10*k)], EDGE)
    draw_on(s, page, [(70, 62), (72, 62), (72, 28), (70, 28)], BOLD)
    draw_on(s, page, [(72, 45), (75, 45)], BOLD)
    draw_on(s, page, loop(rounded(34, 3, 12, 3.4, 1.7)), DETAIL)
