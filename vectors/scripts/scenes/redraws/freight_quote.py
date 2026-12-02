from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fx, fy, rrect, seg

DESCRIPTION = "A ribbed shipping container rests on a weighbridge whose post display reads its load."


def draw(s):
    # The display post at the back.
    s.box(-6, -24, 0, 8, 8, 50, 1)
    s.box(-14, -20, 50, 24, 6, 18, 2)
    d = fy(-14, -14, 50)
    rrect(s, d, 3, 4, 18, 10, 1.2, EDGE)
    for k in range(4):
        seg(s, d, (5 + k*4, 7), (5 + k*4, 11), BOLD)
    s.box(0, 0, 0, 150, 54, 6, 2)
    for x in (2, 148):
        s.line([(x, 2, 6), (x, 52, 6)], DETAIL)
    # Container: corrugated sides, doors at the near +x end.
    s.box(10, 6, 6, 130, 44, 50, .8)
    front = fy(10, 50, 6)
    for k in range(1, 26):
        seg(s, front, (k*5, 3), (k*5, 47), DETAIL)
    s.line([front(0, 3), front(130, 3)], EDGE)
    s.line([front(0, 47), front(130, 47)], EDGE)
    end = fx(140, 50, 6)
    seg(s, end, (22, 2), (22, 48), EDGE)
    for u in (8, 14, 30, 36):
        seg(s, end, (u, 4), (u, 46), BOLD if u == 30 else DETAIL)
    for u in (8, 30):
        rrect(s, end, u - 2, 22, 8, 4, .6, DETAIL)
