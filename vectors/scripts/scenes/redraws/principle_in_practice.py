from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, hcyl

DESCRIPTION = "A spirit level rests on a plank, its bubble centred between the bold marks of its vial."


def draw(s):
    block(s, -10, 4, 0, 170, 30, 6)
    lv = block(s, 0, 10, 6, 150, 14, 16, 1)
    f = front(s, 0, 24, 6)
    for x in (18, 132):
        f.box(x - 8, 4, 16, 8, 3, DETAIL)
    f.box(56, 3, 38, 10, 4, EDGE)
    hcyl(s, 58, 22, 14, 3.2, 34, "x")
    fr = front(s, 0, 25.2, 14)
    fr.oval(75, 0, 4, 2.4, BOLD)
    fr.line([(68, -3), (68, 3)], BOLD)
    fr.line([(82, -3), (82, 3)], BOLD)
    lv.box(70, 4, 10, 6, 3, DETAIL)
