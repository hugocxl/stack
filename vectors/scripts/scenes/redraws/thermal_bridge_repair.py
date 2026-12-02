from math import sin

from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front

DESCRIPTION = "A cutaway wall shows studs with batts between them and a continuous insulation board being fitted over the middle stud."


def draw(s):
    W, H = 132, 92
    s.box(0, 0, 0, W, 5, H, .5)                       # sheathing
    studs = (4, 62, 120)
    for i in range(len(studs) - 1):                   # batts between the studs
        a, b = studs[i] + 8, studs[i + 1]
        bay = front(s, 0, 26, 0)
        s.box(a, 5, 0, b - a, 20, H, .5, DETAIL)
        for k in range(7):
            z = 8 + k*12
            bay.line([(a + 2 + t, z + 3*sin(t/4)) for t in range(0, int(b - a) - 3)], GUIDE)
    for x in studs:
        s.box(x, 5, 0, 8, 24, H, .5)
    board = front(s, 0, 35, 0)
    board.plate([(0, 0), (54, 0), (54, H), (0, H)], 6)
    board.line([(0, H/2), (54, H/2)], DETAIL)
    fit = front(s, 46, 56, 0)                         # the new board, pulled forward
    fit.plate([(0, 0), (40, 0), (40, H), (0, H)], 6, BOLD)
    for v in (H*.25, H*.75):
        fit.circle(6, v, 1.4, DETAIL)
        fit.circle(34, v, 1.4, DETAIL)
    s.line([(66, 30, 0), (66, 50, 0)], GUIDE, dashed=True)
