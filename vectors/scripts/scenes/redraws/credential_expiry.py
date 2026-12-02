from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, circ, dotgrid, front, rr, seg, slab, squircle

DESCRIPTION = "A keycard held up to a wall access reader gets no green light, a clock badge showing its credential has expired."


def draw(s):
    slab(s, front(-10, 0, 0), [(0, 0), (90, 0), (90, 110), (0, 110)], 4)
    reader = front(14, 1, 30)
    slab(s, front(14, 5, 30), squircle(30, 52, 4), 4)
    r = front(14, 5.1, 30)
    circ(s, r, 15, 38, 7, EDGE)
    circ(s, r, 15, 38, 4, DETAIL)
    dotgrid(s, r, 8, 10, 3, 4, 7, 1.4, EDGE)
    circ(s, r, 15, 48, 1.4, BOLD)
    card = front(34, 18, 52)
    slab(s, card, squircle(34, 22, 3), 1, BOLD)
    rr(s, card, 4, 7, 8, 9, 1.5, EDGE)
    seg(s, card, [(16, 14), (28, 14)], DETAIL)
    seg(s, card, [(16, 9), (24, 9)], DETAIL)
    badge(s, "clock", 70, 22, 44, 10)
