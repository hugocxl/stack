from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, rod, side

DESCRIPTION = "A wire shopping cart on four casters carries two selected products in its basket, a bold cereal box and a bottle."


def draw(s):
    W, D = 110, 70
    for x, y in ((10, 6), (100, 6), (10, 64), (100, 64)):
        rod(s, (x, y, 8), (x, y, 0), 4)
        rod(s, (x, y, 12), (x, y, 44), 1.4)
    s.box(8, 4, 12, 94, 62, 2, .5)
    s.box(12, 18, 46, 30, 18, 40, 1, BOLD)
    from scenes.redraws._s8 import turned
    turned(s, [(9, 0), (9, 24), (5, 32), (3, 34), (3, 42), (.01, 42)], 66, 30, 46)
    s.line([(0, 0, 44), (W, 0, 44), (W, D, 44)], EDGE)
    for k in range(1, 9):
        s.line([(k*W/9, 0, 44), (k*W/9 + 2, 0, 90)], GUIDE)
    s.line([(0, 0, 90), (W, 0, 90), (W, D, 90)], EDGE)
    s.line([(0, 0, 44), (0, 0, 90)], EDGE)
    fr = front(s, 0, D, 44)
    sd = side(s, W, D, 44)
    s.solid([(0, 0), (W, 0), (W, D), (0, D)], 44, 46, top=[(-6, -4), (W + 6, -4), (W + 6, D + 4), (-6, D + 4)], crease=False, ink=EDGE)
    s.layers.pop()
    for k in range(1, 10):
        fr.line([(k*W/10, 0), (k*W/10, 46)], DETAIL)
        if k < 7:
            sd.line([(k*D/7, 0), (k*D/7, 46)], DETAIL)
    for z in (15, 30):
        fr.line([(0, z), (W, z)], DETAIL)
        sd.line([(0, z), (D, z)], DETAIL)
    s.line([(0, D, 44), (W, D, 44), (W, 0, 44)], EDGE)
    s.line([(0, D, 90), (W, D, 90), (W, 0, 90)], EDGE)
    s.line([(0, D, 44), (0, D, 90)], EDGE)
    s.line([(W, D, 44), (W, D, 90)], EDGE)
    rod(s, (-14, 0, 104), (-14, D, 104), 3)
    rod(s, (0, 4, 90), (-14, 4, 104), 1.6)
    rod(s, (0, D - 4, 90), (-14, D - 4, 104), 1.6)
