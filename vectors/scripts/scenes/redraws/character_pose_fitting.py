from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, leg

DESCRIPTION = "A jointed four-legged armature stands on a display base, one front leg raised at its ball joints."


def joint(s, x, y, z, ink=EDGE, r=3.2):
    cyl(s, x, y, z - r*.6, r, r*1.2, ink)


def draw(s):
    blk(s, -10, -14, 0, 120, 44, 5, 2)
    leg(s, 50, 8, 5, 30, 1.8)
    for x, y in ((10, 0), (10, 16)):
        s.tube([(x, y, 5), (x, y, 22), (x + 4, y, 40)], 1.6)
        joint(s, x, y, 22)
    s.tube([(10, 8, 42), (86, 8, 44)], 4, EDGE)
    for x in (10, 86):
        joint(s, x, 8, 43, EDGE, 5)
    s.tube([(86, 0, 44), (86, 0, 24), (84, 0, 5)], 1.6)
    joint(s, 86, 0, 24)
    s.tube([(86, 16, 44), (98, 16, 34), (110, 16, 40)], 1.8, BOLD)
    joint(s, 98, 16, 34, BOLD)
    s.tube([(10, 8, 42), (2, 8, 56)], 1.6)
    s.tube([(86, 8, 44), (94, 8, 58)], 2, EDGE)
    cyl(s, 98, 8, 56, 7, 8)
    s.tube([(98, 8, 60), (110, 8, 60)], 3, EDGE)
