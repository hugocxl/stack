from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, portrait, rounded, xz

DESCRIPTION = "A wall rack of reviewer pigeonholes holds a document in each slot but one, which waits empty with a plus badge."


def draw(s):
    cols, rows, w, h, d = 4, 3, 26, 22, 26
    s.box(0, 0, 0, cols*w + 4, d, rows*h + 4, 2)
    front = xz(0, d, 0)
    for j in range(rows):
        for i in range(cols):
            u, v = 2 + i*w, 2 + j*h
            draw_on(s, front, loop(rounded(u + 1.5, v + 1.5, w - 3, h - 3, 1)), EDGE)
            draw_on(s, front, loop(rounded(u + 5, v - 1.2, w - 10, 3, .8)), DETAIL)
            if (i, j) != (2, 1):
                s.box(2 + u + 2, d - 10, v + 2, w - 7, 10.5, h - 8 + (j % 2)*2, .6)
                draw_on(s, xz(2 + u + 2, d + .5, v + 2), [(3, h - 12), (w - 12, h - 12)], DETAIL)
    u, v = 2 + 2*w, 2 + 1*h
    badge(s, "plus", u + w/2, d + 8, v + h/2, 7.5)
