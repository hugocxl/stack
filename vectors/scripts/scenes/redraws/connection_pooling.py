from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rr, seg, top

DESCRIPTION = "A power strip shares its sockets among several plugged-in cords, the newest plug pushed in bold."


def draw(s):
    blk(s, 0, 0, 0, 140, 26, 10, 4)
    deck = top(0, 0, 10)
    rr(s, deck, 6, 7, 12, 12, 2, EDGE)
    seg(s, deck, [(10, 13), (14, 13)], DETAIL)
    for k in range(5):
        u = 30 + k*22
        rr(s, deck, u - 8, 5, 16, 16, 3, DETAIL)
        if k in (0, 2, 3):
            ink = BOLD if k == 3 else EDGE
            blk(s, u - 7, 6, 10, 14, 14, 10, 3, ink)
            s.tube([(u, 6, 16), (u, -14, 16), (u, -40, 2)], 1.8, ink)
        else:
            for d in (-3, 3):
                circ(s, deck, u + d, 13, 1.2, EDGE, n=12)
    s.tube([(140, 13, 5), (160, 13, 5), (166, 13, 0), (180, 13, 0)], 2, EDGE)
