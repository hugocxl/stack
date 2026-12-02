from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rr, seg, slots

DESCRIPTION = "A hosting rack cabinet holds a column of servers with drive bays and status lights, one unit lit in bold."


def draw(s):
    for x, y in ((4, 56), (56, 56)):
        blk(s, x - 3, y - 3, -4, 6, 6, 4, 1)
    blk(s, 0, 0, 0, 60, 60, 120, 2)
    s.box(-2, -2, 120, 64, 64, 4, 2)
    fr = front(0, 60, 0)
    rr(s, fr, 3, 6, 54, 110, 1.5, DETAIL)
    for k in range(9):
        z = 9 + k*11.5
        ink = BOLD if k == 5 else EDGE
        blk(s, 5, 58, z, 50, 3, 10, 1, ink)
        face = front(5, 61, z)
        for i in range(6):
            rr(s, face, 3 + i*5.5, 2.5, 4.5, 5, .8, DETAIL)
        circ(s, face, 42, 5, 1.2, ink)
        circ(s, face, 46, 5, 1.2, DETAIL)
    from scenes.redraws._s1 import side
    slots(s, side(60, 56, 0), 8, 100, 40, 6, 2.2)
