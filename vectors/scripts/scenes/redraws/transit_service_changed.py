from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, front, rod

DESCRIPTION = "A station departure board hangs from two rods, a hooked arrow moving one departure row down to another slot."


def draw(s):
    for x in (24, 126):
        rod(s, (x, -4, 64), (x, -4, 110), 1.4)
    b = front(s, 0, 0, 0)
    b.plate([(0, 0), (150, 0), (150, 66), (0, 66)], 8)
    b.rect(4, 4, 142, 58, 2, DETAIL)
    for i in range(5):
        v = 50 - i*10
        ink = BOLD if i == 1 else DETAIL
        b.rect(10, v - 3, 14, 6, 1, ink)
        b.line([(30, v), (90 if i % 2 else 76, v)], GUIDE if i != 1 else EDGE)
        b.rect(118, v - 3, 18, 6, 1, DETAIL)
    b.line([(70, 40), (32, 40)] + arc_pts(32, 30, 10, 90, 270, 12) + [(44, 20)], BOLD)
    b.line([(40, 23), (44, 20), (40, 17)], BOLD)
