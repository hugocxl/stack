from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, leaning, portrait, rounded, slab, xy, xz

DESCRIPTION = "A portrait plate rests in a shallow folded display stand beside one small standing book."


def draw(s):
    s.box(0, 0, 0, 70, 30, 4, 2)
    s.box(0, 22, 4, 70, 5, 6, 1.5)
    plate = slab(s, leaning(4, 18, 4, .28), rounded(0, 0, 62, 78, 3), 3)
    portrait(s, plate, 31, 48, 17, BOLD)
    for k, length in enumerate((40, 30)):
        draw_on(s, plate, [(31 - length/2, 16 - 7*k), (31 + length/2, 16 - 7*k)], DETAIL)
    s.box(84, 4, 0, 12, 44, 58, 1.5)
    spine = xz(84, 48, 0)
    for v in (10, 46):
        draw_on(s, spine, [(1, v), (11, v)], DETAIL)
    draw_on(s, spine, [(6, 18), (6, 38)], EDGE)
