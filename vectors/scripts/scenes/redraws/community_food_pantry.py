from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, rr, seg, side, top

DESCRIPTION = "A community pantry cupboard stands with both doors open on shelves of cans, cartons and jars."


def can(s, x, y, z, ink=EDGE):
    cyl(s, x, y, z, 5, 12, ink)
    s.ellipse(x, y, z + 9, 5, 5, DETAIL, -45, 135)
    s.ellipse(x, y, z + 3, 5, 5, DETAIL, -45, 135)


def carton(s, x, y, z):
    blk(s, x, y, z, 10, 8, 14, .8)
    s.face([(x, y + 4, z + 18), (x + 10, y + 4, z + 18), (x + 10, y + 8, z + 14), (x, y + 8, z + 14)], EDGE)
    s.face([(x + 10, y, z + 14), (x + 10, y + 8, z + 14), (x + 10, y + 4, z + 18)], EDGE)


def draw(s):
    W, D, H = 72, 32, 96
    s.face([(0, 0, 0), (W, 0, 0), (W, 0, H), (0, 0, H)], EDGE)
    s.face([(0, 0, 0), (0, D, 0), (0, D, H), (0, 0, H)], EDGE)
    for z in (0, 32, 64):
        blk(s, 0, 0, z, W, D, 3, .5)
        zz = z + 3
        if z == 0:
            for k, x in enumerate((8, 20, 32)):
                can(s, x, 12, zz)
            carton(s, 46, 10, zz)
            carton(s, 58, 14, zz)
        elif z == 32:
            for k, x in enumerate((10, 22)):
                s.disk(x, 14, zz, 6, 6, 16)
                cyl(s, x, 14, zz + 16, 4.5, 4)
            for x in (40, 52, 64):
                can(s, x, 16, zz, BOLD if x == 52 else EDGE)
        else:
            carton(s, 6, 10, zz)
            for x in (30, 42):
                can(s, x, 16, zz)
            blk(s, 52, 8, zz, 16, 14, 8, 1)
    s.face([(W, 0, 0), (W, D, 0), (W, D, H), (W, 0, H)], EDGE)
    blk(s, -2, -2, H, W + 4, D + 4, 3, 1)
    blk(s, -2, -2, -6, W + 4, D + 4, 6, 1)
    s.face([(0, D, 0), (0, D + 34, 0), (0, D + 34, H), (0, D, H)], EDGE)
    seg(s, side(0, D + 34, 0), [(4, 4), (30, 4), (30, H - 4), (4, H - 4), (4, 4)], DETAIL)
    s.face([(W, D, 0), (W, D + 34, 0), (W, D + 34, H), (W, D, H)], EDGE)
    door = side(W, D + 34, 0)
    rr(s, door, 4, 4, 26, H - 8, 2, DETAIL)
    seg(s, door, [(26, 44), (26, 54)], EDGE)
