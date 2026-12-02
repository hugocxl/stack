from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, front, rr, seg, slab, slots, squircle, top

DESCRIPTION = "A membership card stands half fed into a paper shredder whose window shows the cut strips, under an X badge."


def draw(s):
    blk(s, 0, 0, 0, 64, 40, 40, 1.5)
    fr = front(0, 40, 0)
    rr(s, fr, 8, 6, 48, 26, 2, EDGE)
    for k in range(10):
        u = 12 + k*4.4
        seg(s, fr, [(u, 7), (u + 1.5, 18), (u - .5, 30)], DETAIL)
    blk(s, -3, -3, 40, 70, 46, 12, 2.5)
    head = top(-3, -3, 52)
    rr(s, head, 8, 18, 54, 4, 1.5, EDGE)
    slots(s, top(-3, -3, 52), 48, 30, 14, 3, 3)
    card = front(11, 17, 52)
    slab(s, card, squircle(48, 22, 3), 1.2, BOLD)
    rr(s, card, 6, 8, 8, 7, 1.5, EDGE)
    seg(s, card, [(18, 6), (40, 6)])
    seg(s, card, [(18, 11), (32, 11)])
    badge(s, "x", 66, 48, 30, 11)
