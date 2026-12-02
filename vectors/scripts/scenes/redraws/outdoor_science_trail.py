from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A wooden trail marker stands beside a gravel path, its arrow board pointing on toward a large leaf-shaped field observation plaque.'


def draw(s):
    b = slab(s, 0, 0, 0, 150, 100, 4, 8)
    t = b.top
    t.line([(0, 40), (50, 46), (100, 60), (150, 64)], EDGE)
    t.line([(0, 22), (50, 28), (100, 44), (150, 48)], EDGE)
    for i in range(16):
        t.circle(6 + i*9, 33 + i*1.6 + (i % 2)*3, .6, GUIDE)
    block(s, 30, 70, 4, 8, 8, 70)
    ar = front(s, 22, 78, 56)
    ar.plate([(0, 0), (34, 0), (34, -4), (44, 6), (34, 16), (34, 12), (0, 12)], 3)
    ar.line([(4, 6), (30, 6)], DETAIL)
    for x in (112,):
        block(s, x, 72, 4, 6, 6, 40)
    lf = lean(s, 96, 80, 40, 30)
    leaf = [(19 + 19*cos(radians(a))*abs(cos(radians(a)))**.2, 26 + 26*sin(radians(a))) for a in range(-90, 271, 10)]
    leaf = [(0 + 19 + 17*sin(radians(a)) * (1 - abs(a - 90)/180*0), 0) for a in []]
    leaf = []
    for a in range(0, 181, 10):
        leaf.append((19 + 18*sin(radians(a))*sin(radians(a/2 + 45)), a/180*46))
    for a in range(180, -1, -10):
        leaf.append((19 - 18*sin(radians(a))*sin(radians(a/2 + 45)), a/180*46))
    lf.plate(leaf, 3, BOLD)
    lf.line([(19, 2), (19, 44)], EDGE)
    for k in range(4):
        v = 10 + k*8
        lf.line([(19, v), (8, v + 6)], DETAIL)
        lf.line([(19, v), (30, v + 6)], DETAIL)
