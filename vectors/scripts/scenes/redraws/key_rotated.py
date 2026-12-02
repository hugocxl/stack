from scenes.redraws._s4 import *

DESCRIPTION = "A key ring holds a worn old key and its newly cut replacement side by side."


def draw(s):
    key(s, 0, 0, 0, 74, 14, GUIDE)
    key(s, 12, 34, 0, 74, 14, BOLD)
    s.tube([(-10 + 12*cos(radians(a)), 17 + 22*sin(radians(a)), 3.2) for a in range(0, 361, 10)], 1.6)
