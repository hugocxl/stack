from scenes.redraws._s1 import BOLD, DETAIL, EDGE, arrow, blk, cyl, front, leg, rr, seg, slab, squircle

DESCRIPTION = "Queue posts with a belt guide the way to an airport check-in desk with its monitor and baggage scale."


def draw(s):
    slab(s, front(-6, -8, 50), squircle(110, 30, 2), 2)
    seg(s, front(-6, -8, 50), [(10, 15), (30, 15)], DETAIL)
    blk(s, 0, 0, 0, 70, 30, 40, 1.5)
    blk(s, -2, -2, 40, 74, 34, 3, 1.5)
    rr(s, front(0, 30, 0), 6, 6, 58, 28, 1.5, DETAIL)
    slab(s, front(14, 12, 43), squircle(26, 18, 2), 2)
    s.box(25, 9, 43, 4, 3, 3, .5)
    blk(s, 72, 4, 0, 40, 26, 8, 1.5)
    s.box(74, 6, 8, 36, 22, 2, 1, BOLD)
    for k in range(5):
        s.line([(77 + k*7, 6.5, 10), (77 + k*7, 27.5, 10)], DETAIL)
    for x, y in ((20, 66), (60, 66), (100, 66)):
        cyl(s, x, y, 0, 6, 1.5)
        leg(s, x, y, 1.5, 34, 1.4)
        cyl(s, x, y, 34, 2, 2)
    s.line([(20, 66, 32), (60, 66, 32)], EDGE)
    s.line([(60, 66, 32), (100, 66, 32)], EDGE)
    arrow(s, [(120, 50, 0), (120, 30, 0)], BOLD, 6)
