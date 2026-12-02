from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, front, rr, seg, top

DESCRIPTION = "Three taped cartons step up in size on the packing floor, the middle size chosen with a check badge."


def carton(s, x, w, d, h, ink=EDGE):
    blk(s, x, 0, 0, w, d, h, 1, ink)
    lid = top(x, 0, h)
    for k in (-3, 3):
        seg(s, lid, [(w/2 + k, 0), (w/2 + k, d)])
    s.line([(x + w/2 - 3, d, h), (x + w/2 - 3, d, h - 8)], DETAIL)
    s.line([(x + w/2 + 3, d, h), (x + w/2 + 3, d, h - 8)], DETAIL)
    seg(s, lid, [(2, d/2), (w - 2, d/2)], DETAIL)
    rr(s, front(x, d, 0), 4, 4, w*.4, h*.3, 1, ink if ink == BOLD else DETAIL)


def draw(s):
    carton(s, 0, 26, 22, 20)
    carton(s, 34, 38, 32, 30, BOLD)
    carton(s, 80, 52, 44, 42)
    badge(s, "check", 64, 36, 40, 10)
