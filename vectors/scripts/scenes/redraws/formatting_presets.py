from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, oval, rrect, seg, turned

DESCRIPTION = "A carousel rack holds a row of rubber stamps, one lifted out to show its printing face."


def stamp(s, x, y, z, ink=EDGE):
    s.box(x - 7, y - 6, z, 14, 12, 6, 1.5, ink=ink)
    turned(s, [(4.5, 0), (3.4, 5), (2.8, 12), (4.8, 18), (5.2, 22), (3.5, 25), (.1, 26)], x, y, z + 6, ink=ink)


def draw(s):
    s.box(0, 0, 0, 110, 36, 6, 2)
    s.box(4, 4, 6, 102, 28, 3, 1.5)
    for k in range(5):
        x = 13 + k*21
        if k == 2:
            s.line([(x - 6, 12, 9), (x + 6, 12, 9), (x + 6, 24, 9), (x - 6, 24, 9), (x - 6, 12, 9)], DETAIL)
            continue
        stamp(s, x, 18, 9)
    # The lifted stamp shows its rubber face below.
    x, y, z = 55, 18, 46
    stamp(s, x, y, z, BOLD)
    s.box(x - 6, y - 5, z - 2, 12, 10, 2, 1, ink=DETAIL)
    f = fy(x - 6, y + 5, z - 2)
    seg(s, f, (2, 1), (10, 1))
