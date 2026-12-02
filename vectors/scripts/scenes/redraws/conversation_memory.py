from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rr, seg, slots, top

DESCRIPTION = "An answering machine keeps past messages on a cassette visible through its lid, its message light on."


def draw(s):
    blk(s, 0, 0, 0, 110, 70, 16, 4)
    deck = top(0, 0, 16)
    rr(s, deck, 8, 8, 56, 34, 3, EDGE)
    s.face([deck(12, 12), deck(60, 12), deck(60, 38), deck(12, 38)], DETAIL)
    rr(s, deck, 16, 16, 40, 18, 2, BOLD)
    for u in (26, 46):
        circ(s, deck, u, 25, 5.5, BOLD)
        circ(s, deck, u, 25, 2, EDGE)
    seg(s, deck, [(31, 22), (41, 22)], DETAIL)
    for k in range(4):
        s.box(8 + k*14, 50, 16, 11, 9, 2.4, 2)
    slots(s, deck, 74, 10, 28, 6, 4)
    circ(s, deck, 96, 54, 3, BOLD)
    circ(s, deck, 84, 54, 3, DETAIL)
