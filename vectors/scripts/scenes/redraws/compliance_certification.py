from scenes.redraws._s1 import BOLD, DETAIL, EDGE, circ, front, rr, seal, seg, slab, squircle

DESCRIPTION = "A wall plaque mounts an engraved certification plate beneath a shield seal, fixed by four screws."


def draw(s):
    at = front(0, 0, 0)
    slab(s, at, squircle(90, 110, 6), 6)
    plate = front(0, .1, 0)
    slab(s, front(0, 1.4, 0), [(10, 10), (80, 10), (80, 100), (10, 100)], 1.3)
    p = front(0, 1.5, 0)
    for u, v in ((15, 15), (75, 15), (15, 95), (75, 95)):
        circ(s, p, u, v, 1.8, EDGE)
        seg(s, p, [(u - 1.2, v - 1.2), (u + 1.2, v + 1.2)], DETAIL)
    shield = [(45, 50), (31, 58), (31, 76), (45, 82), (59, 76), (59, 58), (45, 50)]
    seg(s, p, [(45, 52), (33, 59), (33, 75), (45, 80), (57, 75), (57, 59), (45, 52)], BOLD)
    seg(s, p, [(39, 66), (44, 61), (52, 71)], BOLD)
    seg(s, p, [(26, 40), (64, 40)], EDGE)
    seg(s, p, [(30, 33), (60, 33)], DETAIL)
    seg(s, p, [(34, 27), (56, 27)], DETAIL)
    seal(s, p, 66, 24, 6, EDGE)
