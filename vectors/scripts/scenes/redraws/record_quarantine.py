from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, panel, side, tube

DESCRIPTION = "A crate of records is sealed with crossing straps and a bold padlock hanging from its hasp."


def draw(s):
    block(s, 0, 0, 0, 110, 76, 60)
    block(s, -2, -2, 60, 114, 80, 6)
    f = front(s, 0, 76, 0)
    for k in range(1, 4):
        f.line([(0, k*15), (110, k*15)], DETAIL)
    sd = side(s, 110, 76, 0)
    for k in range(1, 4):
        sd.line([(0, k*15), (76, k*15)], DETAIL)
    for x in (24, 86):
        s.line([(x, 78, 0), (x, 78, 66), (x, 76, 66.1), (x, -2, 66.1)], EDGE)
        s.line([(x + 6, 78, 0), (x + 6, 78, 66), (x + 6, 76, 66.1), (x + 6, -2, 66.1)], EDGE)
    s.line([(112, 40, 0), (112, 40, 66), (110, 40, 66.1), (-2, 40, 66.1)], EDGE)
    s.line([(112, 34, 0), (112, 34, 66), (110, 34, 66.1), (-2, 34, 66.1)], EDGE)
    panel(s, 48, 79, 46, 14, 18, 2, 2)
    tube(s, [(51, 82, 40), (51, 82, 50), (55, 82, 54), (59, 82, 50), (59, 82, 40)], 1.3, BOLD)
    p = panel(s, 46, 84, 22, 18, 18, 5, 3, BOLD)
    p.oval(9, 10, 2, 2, BOLD)
    p.line([(9, 8), (9, 4)], BOLD)
