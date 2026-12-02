from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, rounded, slab, xz

DESCRIPTION = "One picture in three framed renditions, large, medium and small, leans in a row along a picture ledge."


def picture(s, x, y, z, w, h, ink=EDGE):
    face = slab(s, xz(x, y, z), rounded(0, 0, w, h, 1.5), 3.5, ink)
    m = w*.1
    draw_on(s, face, loop(rounded(m, m, w - 2*m, h - 2*m, 1)), DETAIL)
    draw_on(s, face, [(m + 1, m + 1), (w*.42, h*.62), (w*.6, h*.42), (w*.72, h*.55), (w - m - 1, m + 1)], ink)
    draw_on(s, face, circle(w*.72, h*.74, w*.06, n=24), DETAIL)


def draw(s):
    s.box(-6, -4, 0, 150, 14, 5, 2)
    s.box(-6, 8, 5, 150, 3, 6, 1)
    picture(s, 0, 4, 5, 64, 50)
    picture(s, 70, 4, 5, 44, 34, BOLD)
    picture(s, 120, 4, 5, 24, 18)
