from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, rr, seg, top

DESCRIPTION = "A release console's faders sit at zero except one canary channel pushed up its first steps."


def draw(s):
    blk(s, 0, 0, 0, 96, 70, 10, 3)
    deck = top(0, 0, 10)
    for k in range(4):
        u = 14 + k*22
        seg(s, deck, [(u, 10), (u, 56)], DETAIL)
        for v in range(12, 56, 6):
            seg(s, deck, [(u + 3, v), (u + 5, v)], DETAIL)
        circ(s, deck, u, 63, 2.2, DETAIL)
        level = 34 if k == 0 else 52
        ink = BOLD if k == 0 else EDGE
        s.box(u - 7, level - 4, 10, 14, 8, 6, 1.5, ink)
        s.line([(u - 7, level, 16), (u + 7, level, 16)], DETAIL)
    rr(s, deck, 4, 4, 88, 2, 1, DETAIL)
