from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, ring_plate, rod, top

DESCRIPTION = "A city bicycle with a front basket stands on its kickstand, an open-end wrench lying on the ground beside its rear hub."


def draw(s):
    y = 0
    R = 30
    rear, fr = (0, 30), (112, 30)
    for cx, cz in (rear, fr):
        ring_plate(front(s, cx, y, cz), 0, 0, R, 4, 4)
        f = front(s, cx, y - 2, cz)
        for k in range(8):
            from math import cos, radians, sin
            a = radians(22.5*k)
            f.line([(-24*cos(a), -24*sin(a)), (24*cos(a), 24*sin(a))], GUIDE)
        rod(s, (cx, y + 3, cz), (cx, y - 6, cz), 3)
    crank = (46, 30)
    seat_top = (34, 80)
    head = (98, 76)
    for a, b in ((rear, crank), (crank, seat_top), (rear, seat_top), (crank, head), (seat_top, (94, 64)), (head, fr)):
        rod(s, (a[0], y - 2, a[1]), (b[0], y - 2, b[1]), 2.2)
    rod(s, (30, y - 2, 88), (30, y - 2, 82), 1.6)
    s.box(20, y - 7, 88, 24, 10, 4, 4)
    rod(s, (98, y - 2, 76), (102, y - 2, 90), 2)
    rod(s, (102, y - 14, 90), (102, y + 10, 90), 1.8)
    s.box(102, y - 14, 72, 26, 24, 18, 1.5)
    for k in range(1, 5):
        front(s, 102, y + 10, 72).line([(k*5.2, 0), (k*5.2, 18)], DETAIL)
    ring_plate(front(s, crank[0], y + 4, crank[1]), 0, 0, 8, 2, 2)
    rod(s, (46, y + 4, 30), (40, y + 4, 18), 1.4)
    rod(s, (20, y - 2, 30), (26, y - 2, 4), 1.4)
    w = top(s, -24, y + 40, 0)
    w.plate([(0, 4), (34, 4), (34, 8), (0, 8)], 2, BOLD)
    w.plate([(34, 0), (44, 0), (44, 4), (40, 6), (44, 8), (44, 12), (34, 12)], 2, BOLD)
