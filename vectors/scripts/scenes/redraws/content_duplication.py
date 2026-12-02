from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, front, lines, rr, seg, slab, squircle, top

DESCRIPTION = "An office photocopier delivers two identical copies into its side tray, with a plus badge for the duplicate."


def draw(s):
    blk(s, 0, 0, 0, 70, 56, 46, 2)
    fr = front(0, 56, 0)
    for v in (4, 18):
        rr(s, fr, 4, v, 62, 12, 1.5, EDGE)
        seg(s, fr, [(28, v + 9), (42, v + 9)], DETAIL)
    rr(s, fr, 4, 32, 62, 10, 1, DETAIL)
    blk(s, -2, -2, 46, 74, 60, 8, 2)
    s.box(0, 2, 54, 70, 52, 3, 2)
    lid = top(0, 0, 57)
    seg(s, lid, [(4, 6), (66, 6)], DETAIL)
    blk(s, 70, 6, 36, 26, 44, 2, 1.5)
    for k in range(2):
        sheet = slab(s, top(72 + k*.8, 8 - k*1.2, 38.6 + k*1.4), squircle(22, 38, .5), .6, BOLD if k else EDGE)
    lines(s, sheet, 4, 32, (14, 10, 12, 8), 5, DETAIL)
    rr(s, top(0, 0, 57), 50, 40, 16, 12, 1.5, EDGE)
    badge(s, "plus", 104, 20, 64, 10)
