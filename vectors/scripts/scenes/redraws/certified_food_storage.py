from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, cyl, front, rr, seg, slots

DESCRIPTION = "A commercial reach-in refrigerator shows stocked shelves through its two glass doors, with a check badge."


def draw(s):
    blk(s, 0, 0, 0, 90, 50, 120, 2)
    fr = front(0, 50, 0)
    slots(s, fr, 8, 4, 74, 3, 3)
    for k in range(2):
        u = 3 + k*43
        rr(s, fr, u, 14, 41, 102, 2, EDGE)
        rr(s, fr, u + 4, 18, 33, 94, 1.5, DETAIL)
        seg(s, fr, [(u + (36 if k == 0 else 5), 50), (u + (36 if k == 0 else 5), 80)], BOLD if k == 0 else EDGE)
        for v in (44, 72, 98):
            seg(s, fr, [(u + 4, v), (u + 37, v)], DETAIL)
            for i in range(4):
                rr(s, fr, u + 7 + i*8, v + 1, 5, 9 - (i % 2)*3, 1, DETAIL)
    blk(s, -1, -1, 120, 92, 52, 6, 2)
    badge(s, "check", 90, 52, 108, 11)
