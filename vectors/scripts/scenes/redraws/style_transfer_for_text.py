from math import sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arrow2, front

DESCRIPTION = "A typesetter's tray holds upright blocky type on one side and a flowing script strip on the other, a transition arrow between them."


def draw(s):
    s.box(0, 0, 0, 180, 60, 8, 3)
    for i in range(4):
        s.box(10 + i*16, 16, 8, 12, 28, 24, 1)
        front(s, 10 + i*16, 44, 8).line([(3, 6), (3, 18), (9, 18)], EDGE)
    arrow2(front(s, 0, 50, 8), [(80, 12), (106, 12)], EDGE, 5)
    s.box(112, 16, 8, 60, 28, 10, 3, BOLD)
    f = front(s, 112, 44, 8)
    f.line([(4 + t, 5 + 2.6*sin(t/3) + (t % 13 == 0)*0) for t in range(0, 52)], BOLD)
