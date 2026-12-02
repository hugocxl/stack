from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, bubble, front

DESCRIPTION = "Two thick speech panels stand on a ledge, the reader's quote panel stepped forward with bold quote marks and a row of stars."


def draw(s):
    s.box(-10, -50, 0, 190, 90, 6, 4)
    back = front(s, 70, -30, 6)
    back.plate(bubble(100, 64, 10, .7), 6)
    back.rules(12, 50, [72, 60, 66], 9, GUIDE)
    fr = front(s, 0, 20, 6)
    fr.plate(bubble(110, 72, 10, .25), 8, BOLD)
    from math import cos, radians, sin
    for x in (14, 24):
        fr.line([(x, 62), (x - 2, 56)], BOLD)
    fr.rules(12, 48, [84, 76, 60], 9, DETAIL)
    for k in range(5):
        cx, cy = 18 + k*12, 14
        fr.loop([(cx + (4.4 if i % 2 == 0 else 1.8)*cos(radians(90 + 36*i)), cy + (4.4 if i % 2 == 0 else 1.8)*sin(radians(90 + 36*i))) for i in range(10)], EDGE)
