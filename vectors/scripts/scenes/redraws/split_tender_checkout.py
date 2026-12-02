from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, top

DESCRIPTION = "A banknote stands in a clip behind a countertop payment terminal whose card slot holds a chip card below the keypad."


def draw(s):
    note = front(s, -20, -20, 4)
    s.box(10, -26, 0, 44, 10, 6, 2)
    note.plate([(0, 0), (110, 0), (110, 52), (0, 52)], .8)
    note.rect(4, 4, 102, 44, 2, DETAIL)
    note.circle(55, 26, 12, EDGE)
    note.line([(55, 18), (55, 34)], EDGE)
    note.line([(50, 30), (58, 31), (52, 22), (60, 23)], EDGE)
    for x in (16, 94):
        note.circle(x, 26, 5, GUIDE)
    s.solid(rounded(0, 0, 64, 110, 10), 0, 16, top=rounded(0, 6, 64, 98, 10))
    t = top(s, 0, 104, 16)
    t.rect(8, 60, 48, 26, 3, EDGE)
    t.rules(14, 78, [30, 20], 6)
    for j in range(4):
        for i in range(3):
            t.key(10 + i*16, 8 + j*12, 12, 8, 1.4, 2)
    c = top(s, 10, 132, 2)
    c.plate(rounded(0, 0, 44, 34, 3), 1.2, BOLD)
    c.rect(6, 18, 10, 8, 1.5, BOLD)
    c.line([(6, 8), (36, 8)], DETAIL)
