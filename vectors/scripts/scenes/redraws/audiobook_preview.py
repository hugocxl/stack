from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, plane, rounded, slab, smooth, tube

DESCRIPTION = "Over-ear headphones rest on an open hardback book, previewing it by ear."


def draw(s):
    s.box(-4, -2, 0, 128, 84, 5, 3)
    for sign in (-1, 1):
        page = plane((60, 0, 5), (sign*.985, 0, .17), (0, 1, 0))
        slab(s, page, rounded(0, -.01, 58, 80, 2), 5)
        for k in range(8):
            draw_on(s, page, [(8, 12 + 8*k), (50 - (k % 3)*6, 12 + 8*k)], DETAIL)
    for x in (30, 90):
        s.disk(x, 42, 16, 15, 15, 9, EDGE)
        s.ellipse(x, 42, 25, 10, 10, DETAIL)
    band = [(30, 42, 25)] + smooth([(30, 42, 44), (42, 42, 62), (60, 42, 67), (78, 42, 62), (90, 42, 44)], 4) + [(90, 42, 25)]
    tube(s, band, 3, BOLD)
