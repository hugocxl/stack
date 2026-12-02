from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A new office tower is still going up, its top floor an open steel frame beside a small crane, under a plus badge.'


def draw(s):
    b = block(s, 0, 0, 0, 70, 60, 84)
    f = b.front
    for j in range(3):
        for i in range(4):
            f.rect(6 + i*15.5, 30 + j*17, 11, 11, 0, DETAIL)
    f.rect(24, 0, 22, 22, 0, EDGE)
    for j in range(3):
        for i in range(4):
            b.side.rect(5 + i*13.5, 30 + j*17, 9, 11, 0, GUIDE)
    for x, y in ((0, 0), (70, 0), (0, 60), (70, 60)):
        if (x, y) != (0, 0):
            post(s, x, y, 84, 30, 1.4)
    for z in (98, 114):
        s.line([(0, 60, z), (70, 60, z), (70, 0, z)], EDGE)
        s.line([(0, 0, z), (0, 60, z)], DETAIL)
        s.line([(0, 0, z), (70, 0, z)], DETAIL)
    s.line([(0, 60, 84), (70, 60, 114)], GUIDE)
    post(s, 100, 30, 0, 140, 2)
    s.tube([(70, 30, 140), (150, 30, 140)], 1.8)
    s.line([(130, 30, 140), (130, 30, 110)], DETAIL)
    block(s, 125, 25, 102, 10, 10, 8, BOLD)
    badge(s, "plus", 60, 70, 128, 12)
