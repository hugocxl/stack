from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, front, rod_y, rr, slab, glyph

DESCRIPTION = "A closed door carries a moon-marked do-not-disturb hanger on its handle and a pause badge for a quiet period."


def draw(s):
    slab(s, front(-20, 0, 0), [(0, 0), (100, 0), (100, 110), (0, 110)], 4)
    door = front(10, 1, 0)
    slab(s, door, [(0, 0), (48, 0), (48, 96), (0, 96)], 1)
    for v in (8, 52):
        rr(s, door, 6, v, 36, 38, 1, DETAIL)
    slab(s, front(6, 1.5, 0), [(0, 0), (4, 0), (4, 100), (56, 100), (56, 0), (60, 0), (60, 104), (0, 104)], 1.5)
    rod_y(s, 2, 7, 52, 50, 1.8)
    s.tube([(52, 7, 50), (44, 7, 50)], 1.6, EDGE)
    tag = front(40, 8.5, 14)
    slab(s, tag, [(0, 0), (22, 0), (22, 30), (16, 34), (16, 38), (6, 38), (6, 34), (0, 30)], 1, BOLD)
    circ(s, tag, 11, 34, 3.5, BOLD)
    glyph(s, "moon", 51, 8.6, 30, 6, BOLD)
    badge(s, "pause", 74, 6, 80, 11)
