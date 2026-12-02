from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rr, seg, slab, squircle, tilt

DESCRIPTION = "A phone on a desk stand shows a large sample subtitle above a text-size slider with its knob pushed right."


def draw(s):
    blk(s, 0, 0, 0, 50, 44, 3, 4)
    s.face([(6, 4, 3), (44, 4, 3), (44, 14, 40), (6, 14, 40)], EDGE)
    phone = tilt(7, 32, 5, 72)
    slab(s, phone, squircle(36, 72, 6), 3.5)
    rr(s, phone, 2.5, 2.5, 31, 67, 4, DETAIL)
    seg(s, phone, [(14, 66), (22, 66)], DETAIL)
    rr(s, phone, 6, 34, 24, 18, 2, DETAIL)
    seg(s, phone, [(9, 42), (27, 42)], BOLD)
    seg(s, phone, [(12, 38), (24, 38)], BOLD)
    seg(s, phone, [(7, 16), (29, 16)], EDGE)
    seg(s, phone, [(7, 16), (22, 16)], BOLD)
    circ(s, phone, 22, 16, 2.6, BOLD)
    circ(s, phone, 7, 22, 1.1, DETAIL)
    circ(s, phone, 29, 22, 2, DETAIL)
    blk(s, 2, 30, 3, 46, 5, 6, 1.5)
