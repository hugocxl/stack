from scenes.redraws._s4 import *

DESCRIPTION = "In a wall breaker panel one switch has tripped down to isolate its circuit while the others stay up."


def draw(s):
    s.box(0, 0, 0, 104, 22, 130, 4)
    door = F(0, 22, 0)
    rect(s, door, 6, 6, 92, 118, 3, DETAIL)
    for c in range(2):
        for r in range(5):
            x = 14 + c*46
            z = 16 + r*21
            tripped = (c, r) == (1, 2)
            s.box(x, 22, z, 30, 6, 15, 2, EDGE)
            f = F(x, 28, z)
            rect(s, f, 9, 2.5, 12, 10, 1.5, DETAIL)
            if tripped:
                s.box(x + 11, 28, z + 2.5, 8, 10, 4, 1.2, BOLD)
            else:
                s.box(x + 11, 28, z + 8.5, 8, 6, 4, 1.2, EDGE)
    s.line([(14 + 46 - 8, 28, 16 + 2*21 + 10), (14 + 46 - 3, 28, 16 + 2*21 + 4)], BOLD)
