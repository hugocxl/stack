from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, oval, rrect

DESCRIPTION = "Modular storage cubes clip onto a studded base plate while one more cube is lowered onto a free socket."


def cube(s, x, y, z, a=30, ink=EDGE, drawer=True):
    s.box(x, y, z, a, a, a, 3, ink=ink)
    f = fy(x, y + a, z)
    if drawer:
        rrect(s, f, 4, 4, a - 8, a - 8, 2, DETAIL)
        rrect(s, f, a/2 - 5, a - 12, 10, 3, 1, ink if ink == BOLD else DETAIL)
    for sx in (8, a - 8):
        for sy in (8, a - 8):
            s.line([(x + sx + p, y + sy + q, z + a) for p, q in oval(0, 0, 3, 3, count=24)], DETAIL)


def draw(s):
    s.box(0, 0, 0, 104, 70, 5, 2)
    for x in range(10, 100, 17):
        for y in range(10, 66, 17):
            s.disk(x, y, 5, 3, 3, 2)
    cube(s, 2, 2, 7, 32)
    cube(s, 36, 2, 7, 32)
    cube(s, 2, 2, 39, 32)
    cube(s, 2, 36, 7, 32)
    s.line([(86, 52, 9), (86, 52, 40)], GUIDE, dashed=True)
    cube(s, 70, 36, 48, 32, BOLD)
