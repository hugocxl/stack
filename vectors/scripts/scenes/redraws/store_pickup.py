from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, Frame, front

DESCRIPTION = "A parcel protrudes from the one opened compartment of a store pickup locker bank with a keypad panel."


def draw(s):
    W, D, H = 130, 44, 120
    s.box(0, 0, 0, W, D, H, 2)
    s.box(-3, -3, H, W + 6, D + 6, 6, 2)
    f = front(s, 0, D, 0)
    for c in range(3):
        for r in range(3):
            x0, z0 = 4 + c*42, 6 + r*38
            if c == 1 and r == 2:
                f.rect(x0, z0, 38, 34, 1, DETAIL)
                f.rect(x0 + 6, z0 + 6, 26, 22, 2, EDGE)
                f.rules(x0 + 9, z0 + 23, [16, 12], 5, DETAIL)
                for k in range(3):
                    f.circle(x0 + 12 + k*7, z0 + 11, 1.6, DETAIL)
                continue
            if (c, r) == (0, 1):
                continue
            f.rect(x0, z0, 38, 34, 1.5, DETAIL)
            f.line([(x0 + 32, z0 + 14), (x0 + 32, z0 + 20)], DETAIL)
    x0, z0 = 4, 44
    f.rect(x0, z0, 38, 34, 1, EDGE)
    door = Frame(s, (x0, D, z0), (0, 1, 0), (0, 0, 1))
    door.plate([(0, 0), (36, 0), (36, 34), (0, 34)], 2)
    s.box(x0 + 4, D - 30, z0 + 1, 30, 44, 22, 1.5, BOLD)
    s.line([(x0 + 19, D - 30, z0 + 23), (x0 + 19, D + 14, z0 + 23)], DETAIL)
    front(s, x0 + 4, D + 14, z0 + 1).line([(15, 22), (15, 14)], DETAIL)
