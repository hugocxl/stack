from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, leaning, loop, rounded, slab

DESCRIPTION = "A recent issue is propped up on a magazine rack in front of folded back issues of different page proportions."


def issue(s, x, y, w, h, ink=EDGE, lean=.3, z=6):
    face = slab(s, leaning(x, y, z, lean), rounded(0, 0, w, h, 1), 2, ink)
    draw_on(s, face, [(6, h - 10), (w - 6, h - 10)], ink)
    draw_on(s, face, loop(rounded(6, h*.35, w - 12, h*.38, 1)), DETAIL)
    for k in range(3):
        draw_on(s, face, [(6, h*.28 - 5*k), (w*(.8 if k % 2 else .6), h*.28 - 5*k)], DETAIL)
    return face


def draw(s):
    s.box(0, -40, 0, 140, 76, 6, 3)
    issue(s, 70, -28, 56, 74, EDGE, .2)
    issue(s, 10, -14, 64, 60, EDGE, .25)
    issue(s, 80, -6, 44, 56, EDGE, .25)
    s.box(0, 22, 6, 140, 4, 10, 1)
    issue(s, 30, 14, 60, 82, BOLD, .32)
