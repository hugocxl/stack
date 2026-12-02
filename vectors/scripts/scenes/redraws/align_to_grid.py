from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, circle, draw_on, loop, rounded, xy

DESCRIPTION = "On a ruled pegboard grid one raised tile is lowered onto its square, a corner handle marking the intersection it snaps to."


def draw(s):
    s.box(0, 0, 0, 120, 100, 5, 4)
    top = xy(0, 0, 5)
    for k in range(1, 6):
        draw_on(s, top, [(k*20, 2), (k*20, 98)], DETAIL)
    for k in range(1, 5):
        draw_on(s, top, [(2, k*20), (118, k*20)], DETAIL)
    for i in range(1, 6):
        for j in range(1, 5):
            draw_on(s, top, circle(i*20, j*20, 1.1, n=10), EDGE)
    for u, v in ((20, 20), (80, 60)):
        s.box(u + 1.5, v + 1.5, 5, 17, 17, 4, 2)
    for x, y in ((40, 40), (80, 40), (40, 80)):
        s.line([(x, y, 5), (x, y, 22)], GUIDE, dashed=True)
    s.box(41.5, 41.5, 22, 37, 37, 5, 3, BOLD)
    draw_on(s, xy(41.5, 41.5, 27), loop(rounded(5, 5, 27, 27, 2)), DETAIL)
    s.box(36, 36, 5, 8, 8, 4, 2, BOLD)
