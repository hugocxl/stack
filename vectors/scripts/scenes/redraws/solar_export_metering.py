from math import cos, radians, sin

from geometry import oval
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arrow2, front

DESCRIPTION = "A wall electricity meter has a sun emblem above its glass window, where a bold export arrow points out past the register dials."


def draw(s):
    b = front(s, -10, -10, 0)
    b.plate([(0, 0), (110, 0), (110, 150), (0, 150)], 4)
    s.box(0, -10, 10, 90, 46, 120, 8)
    f = front(s, 0, 36, 10)
    f.circle(45, 104, 7, EDGE)
    for k in range(8):
        a = radians(45*k)
        f.line([(45 + 10*cos(a), 104 + 10*sin(a)), (45 + 13*cos(a), 104 + 13*sin(a))], EDGE)
    win = f.at(0, 0, 0).raised(oval(45, 56, 34, 30, 0, 360, 56)[:-1], 6)
    win.circle(45, 56, 30, DETAIL) if False else None
    for i in range(4):
        win.rect(17 + i*15, 66, 11, 10, 1, DETAIL)
    arrow2(win, [(20, 46), (74, 46)], BOLD, 7)
    win.line([(26, 34), (64, 34)], GUIDE)
    f.rect(30, 6, 30, 8, 2, DETAIL)
