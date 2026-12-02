from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, front, rr, seg, slab, squircle, top

DESCRIPTION = "An identity card stands in the slot of a desktop card reader whose status light confirms it, with a check badge."


def draw(s):
    blk(s, 0, 0, 0, 70, 50, 16, 5)
    deck = top(0, 0, 16)
    rr(s, deck, 8, 20, 54, 4, 1.5, EDGE)
    card = front(10, 22, 12)
    slab(s, card, squircle(50, 34, 3), 1, BOLD)
    rr(s, card, 5, 10, 14, 18, 1.5, EDGE)
    circ(s, card, 12, 21, 3.5, DETAIL)
    seg(s, card, [(7, 12), (12, 15.5), (17, 12)], DETAIL)
    for k, w in enumerate((22, 16, 20)):
        seg(s, card, [(24, 24 - k*5), (24 + w, 24 - k*5)], EDGE if k == 0 else DETAIL)
    for k in range(3):
        circ(s, front(0, 50, 0), 46 + k*7, 8, 1.4, BOLD if k == 0 else DETAIL, n=12)
    badge(s, "check", 70, 46, 40, 10)
