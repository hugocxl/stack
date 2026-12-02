from scenes.redraws._s1 import (BOLD, DETAIL, EDGE, blk, cyl, front, lines, rr, seg, slab, squircle, top)

DESCRIPTION = "A bathroom vanity with a basin and a bold faucet carries a fixture-schedule tag hung from its spout."


def draw(s):
    blk(s, 0, 0, 0, 84, 44, 44, 1.5)
    fr = front(0, 44, 0)
    for u in (4, 43):
        rr(s, fr, u, 4, 37, 34, 1.5, EDGE)
    for u in (37, 47):
        seg(s, fr, [(u, 24), (u, 32)], EDGE)
    blk(s, -3, -3, 44, 90, 50, 4, 2)
    deck = top(0, 0, 48)
    # Basin: an oval bowl cut into the counter.
    from geometry import oval
    rim = oval(42, 26, 22, 14, count=64)
    s.face([deck(u, v) for u, v in rim], EDGE)
    s.line([deck(u, v) for u, v in oval(42, 26, 18, 10.5, count=64)], DETAIL)
    s.line([(42 + a, 26 + b, 40) for a, b in oval(0, 0, 2.5, 2.5, count=16)], DETAIL)
    # Faucet: a column, a spout over the bowl, and two handles.
    s.tube([(42, 7, 48), (42, 7, 66), (42, 10, 70), (42, 17, 70), (42, 19, 66)], 2.3, BOLD)
    for x in (30, 54):
        cyl(s, x, 7, 48, 3.2, 5)
        s.tube([(x, 7, 53), (x, 7, 56)], 1.4, EDGE)
    # Schedule tag hanging from the spout on a cord.
    s.line([(42, 19, 66), (42, 22, 54)], DETAIL)
    tag = front(30, 22, 25)
    slab(s, tag, [(0, 0), (24, 0), (24, 25), (16, 30), (8, 30), (0, 25)], 1.2)
    from scenes.redraws._s1 import circ
    circ(s, tag, 12, 26, 1.4, EDGE)
    for k, v in enumerate((19, 13, 7)):
        rr(s, tag, 4, v - 1.5, 3, 3, .6, EDGE)
        seg(s, tag, [(9, v), (20 - 4*(k % 2), v)])
