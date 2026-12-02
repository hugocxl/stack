from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rr, seg, slab, top

DESCRIPTION = "A sealed evidence box carries a strip of tamper tape and a hanging custody tag with three signed entries."


def draw(s):
    blk(s, 0, 0, 0, 80, 54, 40, 1.5)
    s.box(-2, -2, 36, 84, 58, 7, 1.5)
    s.line([(-2, 56, 36), (82, 56, 36)], EDGE)
    lid = top(-2, -2, 43)
    # Tamper tape: over the lid and down the front.
    for u in (36, 46):
        seg(s, lid, [(u, 0), (u, 58)], BOLD)
        s.line([(u - 2, 56, 43), (u - 2, 56, 18)], BOLD)
    for v in range(6, 56, 8):
        seg(s, lid, [(38, v), (44, v + 3)], DETAIL)
    for z in (22, 28, 34):
        s.line([(36, 56, z), (42, 56, z - 3)], DETAIL)
    seg(s, front(0, 54, 0), [(5, 5), (75, 5)])
    # Hanging tag on a cord from a grommet.
    fr = front(0, 56.5, 0)
    circ(s, fr, 62, 32, 1.4, EDGE)
    tag = front(52, 58, 4)
    s.line([(62, 56.5, 32), (64, 58, 27)], DETAIL)
    slab(s, tag, [(0, 0), (24, 0), (24, 20), (18, 25), (6, 25), (0, 20)], 1)
    circ(s, tag, 12, 21, 1.3, EDGE)
    for k, v in enumerate((15, 10, 5)):
        circ(s, tag, 5, v, 1.2, EDGE, n=12)
        seg(s, tag, [(8, v), (10, v + 1.5), (12, v - 1), (15, v + 1), (19, v)])
    seg(s, tag, [(5, 13.8), (5, 6.2)], DETAIL)
