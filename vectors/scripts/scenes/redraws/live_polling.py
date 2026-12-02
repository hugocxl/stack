from scenes.redraws._s4 import *

DESCRIPTION = "Three clear voting tubes stand on a base, their token stacks at different heights as one more token drops into the middle tube."


def draw(s):
    s.box(0, 0, 0, 160, 50, 10, 4)
    for i, n in enumerate((4, 9, 6)):
        x = 30 + i*50
        for k in range(n):
            s.disk(x, 25, 10 + k*6, 13, 13, 5, BOLD if (i == 1 and k == n - 1) else EDGE)
        top = 10 + 100
        s.line([(x + 15*cos(radians(a)), 25 + 15*sin(radians(a)), top) for a in range(0, 361, 8)], EDGE)
        for a in (135, -45):
            s.line([(x + 15*cos(radians(a)), 25 + 15*sin(radians(a)), 10), (x + 15*cos(radians(a)), 25 + 15*sin(radians(a)), top)], EDGE)
        s.line([(x + 15*cos(radians(a)), 25 + 15*sin(radians(a)), 10) for a in range(-45, 136, 8)], EDGE)
    s.disk(80, 25, 124, 12, 12, 5, BOLD)
    s.line([(80, 25, 118), (80, 25, 112)], GUIDE)
