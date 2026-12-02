from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, keycaps, lines, rr, seg, slab, squircle, top

DESCRIPTION = "A desk calculator sits beside a change-order slip whose original amount is struck through above its revised total."


def draw(s):
    slip = slab(s, top(0, 6, 1), squircle(54, 78, 2), 1)
    lines(s, slip, 7, 10, (30, 22), 6, EDGE)
    for k in range(3):
        seg(s, slip, [(7, 26 + k*8), (30, 26 + k*8)])
        seg(s, slip, [(38, 26 + k*8), (47, 26 + k*8)])
    seg(s, slip, [(36, 51), (49, 51)], EDGE)
    seg(s, slip, [(34, 52.5), (51, 49.5)], EDGE)
    rr(s, slip, 30, 60, 20, 10, 2, BOLD)
    seg(s, slip, [(34, 65), (46, 65)], BOLD)
    blk(s, 64, 0, 0, 48, 74, 7, 4)
    deck = top(64, 0, 7)
    rr(s, deck, 6, 5, 36, 14, 1.5, EDGE)
    seg(s, deck, [(22, 12), (38, 12)], DETAIL)
    keycaps(s, 70, 24, 7, 4, 5, 7.4, 7, 1.8, 1.6, bold=(3, 4))
