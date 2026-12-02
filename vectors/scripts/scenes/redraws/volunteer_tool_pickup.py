from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod, side

DESCRIPTION = "A pickup locker stands with one compartment door swung open and a handled tool case set out in front of it."


def draw(s):
    W, D, H = 120, 44, 110
    s.box(0, 0, 0, W, D, H, 2)
    face = front(s, 0, D, 0)
    cells = [(x, z) for x in range(3) for z in range(3)]
    for c, r in cells:
        x0, z0 = 4 + c*38, 4 + r*35
        if (c, r) == (1, 1):
            continue
        face.rect(x0, z0, 36, 33, 1.5, DETAIL)
        face.line([(x0 + 30, z0 + 13), (x0 + 30, z0 + 20)], DETAIL)
    x0, z0 = 42, 39
    face.rect(x0, z0, 36, 33, 1, EDGE)
    s.box(x0 + 1, D - 30, z0 + 1, 34, 1, 31, .5, GUIDE)
    door = side(s, x0, D, z0)
    door = type(door)(s, (x0, D, z0), (0, 1, 0), (0, 0, 1))
    door.plate([(0, 0), (34, 0), (34, 33), (0, 33)], 2)
    door.line([(28, 13), (28, 20)], DETAIL)
    s.box(20, D + 18, 0, 64, 30, 26, 3, BOLD)
    rod(s, (40, D + 33, 26), (40, D + 33, 33), 1.6)
    rod(s, (64, D + 33, 26), (64, D + 33, 33), 1.6)
    rod(s, (39, D + 33, 33), (65, D + 33, 33), 2.2)
    front(s, 20, D + 48, 0).line([(0, 18), (64, 18)], DETAIL)
