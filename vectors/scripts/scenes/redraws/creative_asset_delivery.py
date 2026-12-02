from scenes.redraws._s1 import BOLD, DETAIL, EDGE, arrow, blk, circ, rr, seg, slab, squircle, top

DESCRIPTION = "A zipped portfolio case lies on its side with a photo print sliding out of its open end toward the client."


def draw(s):
    blk(s, 0, 0, 0, 100, 74, 6, 4)
    lid = top(0, 0, 6)
    rr(s, lid, 3, 3, 94, 68, 3, DETAIL, dashed=True)
    s.tube([(30, 74, 4), (34, 82, 4), (66, 82, 4), (70, 74, 4)], 1.8, EDGE)
    photo = slab(s, top(64, 10, 3.6), squircle(58, 46, .5), .5, BOLD)
    seg(s, photo, [(4, 10), (18, 24), (30, 16), (44, 34), (54, 22)], DETAIL)
    circ(s, photo, 44, 12, 4, DETAIL)
    arrow(s, [(126, 34, 0), (148, 34, 0)], EDGE, 6)
