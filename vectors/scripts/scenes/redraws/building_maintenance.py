from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, front, rod_x, rr, seg, slots, top

DESCRIPTION = "A window-cleaning cradle hangs on cables from the roof of a flat-roofed office building for upkeep."


def draw(s):
    blk(s, 0, 0, 0, 70, 54, 100, 1.5)
    s.box(-2, -2, 100, 74, 58, 4, 1.5)
    blk(s, 10, 10, 104, 24, 18, 10, 1)
    slots(s, front(10, 28, 104), 4, 3, 16, 3, 2.4)
    fr = front(0, 54, 0)
    for j in range(6):
        for i in range(4):
            rr(s, fr, 6 + i*16, 10 + j*14, 10, 9, .6, DETAIL)
    rr(s, fr, 27, 0, 16, 8, .6, EDGE)
    for x in (12, 58):
        s.box(x - 2, 50, 104, 4, 14, 2, .6)
        s.line([(x, 63, 104), (x, 63, 58)], DETAIL)
    blk(s, 6, 58, 50, 58, 10, 3, 1, BOLD)
    s.face([(6, 68, 53), (64, 68, 53), (64, 68, 61), (6, 68, 61)], BOLD)
    seg(s, front(6, 68, 53), [(0, 4), (58, 4)], DETAIL)
    badge(s, "refresh", 70, 60, 20, 11)
