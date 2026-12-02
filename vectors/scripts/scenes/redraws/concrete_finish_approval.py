from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, slab, top

DESCRIPTION = "A finishing trowel rests on a concrete sample slab with exposed aggregate along one edge, under a check badge."


def draw(s):
    blk(s, 0, 0, 0, 100, 70, 14, 1)
    face = top(0, 0, 14)
    import random
    rnd = random.Random(4)
    for k in range(46):
        u, v = rnd.uniform(4, 34), rnd.uniform(4, 66)
        circ(s, face, u, v, rnd.uniform(.6, 1.6), DETAIL, n=10)
    s.line([face(38, 2), face(38, 68)], DETAIL)
    blade = [(0, 0), (52, 0), (60, 12), (52, 24), (0, 24)]
    slab(s, top(42, 26, 15.4), blade, 1.2, BOLD)
    s.tube([(60, 38, 15.4), (60, 38, 24), (66, 38, 28), (88, 38, 28)], 1.4, EDGE)
    s.tube([(80, 38, 28), (96, 38, 28)], 3.2, EDGE)
    badge(s, "check", 100, 72, 22, 11)
