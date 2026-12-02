from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A bus-stop pole carries a lit timetable case with four departure rows under a round crescent-moon emblem.'


def draw(s):
    slab(s, -10, -10, 0, 20, 20, 3, 3)
    post(s, 0, 0, 3, 130, 2.6)
    r = front(s, 0, 3, 124)
    r.plate(circ(0, 0, 14), 3, BOLD)
    r.circle(0, 0, 11, DETAIL)
    r.glyph("moon", 0, 0, 7, BOLD)
    b = block(s, 4, -6, 40, 54, 10, 70)
    f = b.front
    f.rect(4, 4, 46, 62, 2, EDGE)
    f.rect(8, 52, 38, 10, 1, DETAIL)
    for i in range(4):
        y = 40 - i*9
        f.line([(8, y), (20, y)], DETAIL)
        f.line([(26, y), (46, y)], DETAIL)
    f.line([(8, 8), (46, 8)], GUIDE)
    b.side.line([(2, 4), (2, 66)], GUIDE)
