from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fx, fy, rrect, turned

DESCRIPTION = "A gallery maquette with two walls shows framed works, two plinths and a dashed plot where one new plinth is placed."


def draw(s):
    W, D = 96, 70
    s.box(0, 0, 0, W, D, 5, 2)
    s.box(0, 0, 5, W, 4, 46, 1)
    s.box(0, 4, 5, 4, D - 4, 46, 1)
    back = fy(0, 4, 5)
    for u, w, h in ((12, 22, 16), (42, 14, 20), (64, 22, 14)):
        rrect(s, back, u, 16, w, h, 1, EDGE)
        rrect(s, back, u + 2.5, 18.5, w - 5, h - 5, .8, DETAIL)
    side = fx(4, D, 5)
    rrect(s, side, 14, 14, 24, 18, 1, EDGE)
    rrect(s, side, 16.5, 16.5, 19, 13, .8, DETAIL)
    for x in range(14, W, 22):
        s.line([(x, 4, 49), (x, 9, 45)], GUIDE)
    s.box(18, 22, 5, 12, 12, 16, 1)
    turned(s, [(.1, 0), (4, 1), (5, 6), (2, 11), (3, 14)], 24, 28, 21)
    s.box(62, 14, 5, 12, 12, 11, 1)
    # The planned plinth: its footprint is dashed on the floor and the new block stands in it.
    s.line([(48, 40, 5), (72, 40, 5), (72, 60, 5), (48, 60, 5), (48, 40, 5)], GUIDE, dashed=True)
    s.box(54, 45, 5, 12, 10, 20, 1, ink=BOLD)
