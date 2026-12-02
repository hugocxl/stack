from scenes.redraws._s3 import BOLD, DETAIL, EDGE, coins, fy, rrect, seg

DESCRIPTION = "A graduation cap with a tassel rests on a stack of course books beside a short coin stack."


def book(s, x, y, z, w, d, h, ink=EDGE):
    s.box(x, y, z, w, d, h, 1.2, ink=ink)
    f = fy(x, y + d, z)
    for v in (h*.3, h*.7):
        seg(s, f, (3, v), (w - 3, v))
    side = lambda u, v: (x + w, y + d - u, z + v)
    for k in range(1, 4):
        s.line([side(2, h*k/4), side(d - 2, h*k/4)], DETAIL)


def draw(s):
    book(s, 0, 0, 0, 70, 50, 12)
    book(s, 4, 3, 12, 64, 46, 10)
    book(s, 2, 1, 22, 66, 48, 11)
    # Mortarboard: a skull cap and a square board on top.
    s.box(18, 10, 33, 34, 30, 10, 6)
    s.solid([(10, 2), (60, 2), (60, 48), (10, 48)], 43, 2.4, ink=BOLD)
    s.disk(35, 25, 45.4, 2.5, 2.5, 1.6)
    s.line([(35, 25, 47), (60, 25, 45.4), (60, 25, 30)], DETAIL)
    s.disk(60, 25, 24, 1.8, 1.8, 6)
    coins(s, 92, 30, 0, 11, 5)
