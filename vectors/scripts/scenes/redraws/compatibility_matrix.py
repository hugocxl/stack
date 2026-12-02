from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, phone_up, rr, seg, slab, squircle

DESCRIPTION = "A charging dock holds a tablet, a phone and an earbud case side by side, each status light lit to show it fits."


def draw(s):
    blk(s, 0, 0, 0, 130, 40, 10, 4)
    tab = front(8, 18, 10)
    slab(s, tab, squircle(56, 74, 5), 4)
    rr(s, tab, 3, 3, 50, 68, 3, DETAIL)
    scr = phone_up(s, 72, 20, 10, 28, 54, 4, BOLD)
    s.box(106, 10, 10, 20, 16, 14, 6)
    s.line([(106, 26, 18), (126, 26, 18)], DETAIL)
    fr = front(0, 40, 0)
    for u in (36, 86, 116):
        circ(s, fr, u, 5, 1.6, EDGE)
        seg(s, fr, [(u - 1, 5), (u - .2, 4), (u + 1.2, 6.2)], DETAIL)
    for x, w in ((6, 60), (70, 32)):
        seg(s, front(x, 22.5, 10), [(0, .1), (w, .1)], DETAIL)
