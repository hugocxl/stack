from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, card_flat, rr, seg, slots, side, top

DESCRIPTION = "A desktop card printer feeds a new company card into its output tray, with a plus badge for the issued card."


def draw(s):
    blk(s, 6, -12, 32, 58, 34, 10, 2)
    for k in range(4):
        s.line([(8, 22, 34 + k*2), (62, 22, 34 + k*2)], DETAIL)
    blk(s, 0, 0, 0, 70, 60, 32, 4)
    lid = top(0, 0, 32)
    rr(s, lid, 46, 40, 18, 12, 1.5, EDGE)
    seg(s, lid, [(4, 30), (66, 30)], DETAIL)
    slots(s, side(70, 56, 0), 6, 8, 20, 4, 3)
    seg(s, top(0, 0, 10), [(10, 60), (60, 60)], EDGE)
    blk(s, 6, 60, 2, 58, 34, 2, 1.5)
    card_flat(s, 8, 58, 4, 54, 34, BOLD)
    badge(s, "plus", 72, 94, 16, 10)
