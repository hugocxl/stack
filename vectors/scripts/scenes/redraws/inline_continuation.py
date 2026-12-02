from scenes.redraws._s4 import *

DESCRIPTION = "A typewriter holds a sheet whose typed line ends at the cursor, the suggested continuation shown in faint dashes."


def draw(s):
    a = 18
    paper = lean(22, 22, 40, a)
    slab(s, paper, squircle(96, 70, 1), .8)
    lines(s, paper, 10, 58, [70, 62], 7)
    s.line([paper(10, 44), paper(44, 44)], EDGE)
    s.line([paper(47, 40), paper(47, 48)], BOLD)
    s.line([paper(52, 44), paper(84, 44)], DETAIL, dashed=True)
    s.line([paper(10, 37), paper(60, 37)], GUIDE, dashed=True)
    s.tube([(4, 26, 40), (136, 26, 40)], 7)
    for x in (0, 136):
        s.disk(x, 26, 34, 6, 6, 12)
    s.box(6, 30, 0, 128, 72, 30, 8)
    s.box(10, 30, 30, 120, 12, 6, 3)
    keyboard_keys(s, 16, 48, 30, 11, 3, 9.2, 1.9, cap=3)
    s.box(36, 92, 30, 66, 8, 3, 2)
    f = F(6, 102, 0)
    rect(s, f, 10, 8, 108, 12, 3, DETAIL)
