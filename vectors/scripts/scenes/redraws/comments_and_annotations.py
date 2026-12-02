from scenes.redraws._s1 import BOLD, DETAIL, EDGE, lines, open_book, pencil, rr, seg, slab, squircle, top

DESCRIPTION = "An open book carries a sticky note on one passage and index flags along its top edge, with a pencil beside it."


def draw(s):
    for u in (14, 26, 38):
        s.box(u, -10, 1.4, 8, 14, .5, .8, EDGE)
    left, right = open_book(s, 0, 0, 0, 120, 78)
    for k in range(10):
        seg(s, left, [(7, 10 + k*6.5), (7 + (46, 40, 48, 30, 44, 38, 46, 34, 42, 20)[k], 10 + k*6.5)])
    for k in range(10):
        seg(s, right, [(6, 10 + k*6.5), (6 + (44, 40, 46, 26, 42, 36, 30, 44, 38, 22)[k], 10 + k*6.5)])
    rr(s, left, 5, 34, 44, 11, 1, EDGE)
    x, y, z = right(16, 40)
    note = slab(s, top(x, y, z + 1), squircle(28, 26, .5), .5, BOLD)
    lines(s, note, 4, 8, (18, 14, 20), 5, EDGE)
    pencil(s, (100, 90, 1), (136, 76, 1), 2)
