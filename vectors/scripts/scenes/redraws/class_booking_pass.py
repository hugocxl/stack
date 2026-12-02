from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rbox, rr, seg, slab, squircle, top

DESCRIPTION = "A class punch pass lies beside a ticket punch, three of its session holes already punched through."


def draw(s):
    card = slab(s, top(0, 0, 1.4), squircle(74, 46, 4), 1.4)
    seg(s, card, [(8, 10), (14, 8), (20, 10), (20, 18), (14, 16), (8, 18), (8, 10)], EDGE)
    seg(s, card, [(14, 8), (14, 16)], EDGE)
    seg(s, card, [(26, 11), (56, 11)], EDGE)
    seg(s, card, [(26, 16), (46, 16)])
    for k in range(8):
        u = 9 + k*8
        if k < 3:
            circ(s, card, u, 34, 2.4, BOLD if k == 2 else EDGE)
            s.line([(u + 2.4*__import__('math').cos(a/10), 34 + 2.4*__import__('math').sin(a/10), 0) for a in range(-8, 24)], DETAIL)
        else:
            circ(s, card, u, 34, 2.4, DETAIL)
    seg(s, card, [(5, 27), (69, 27)], DETAIL, dashed=True)
    # A hand ticket punch: two levers hinged at the back, closed jaws over the card's edge.
    blk(s, 84, 6, 0, 12, 46, 5, 4)
    s.box(84, 4, 5, 12, 8, 6, 2)
    rbox(s, (84, 8, 9), (12, 0, 0), (0, 44, 6), (0, 0, 5), BOLD)
    circ(s, top(84, 4, 11), 6, 4, 1.6, EDGE)
