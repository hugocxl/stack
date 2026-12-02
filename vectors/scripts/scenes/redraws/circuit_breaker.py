from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, front, rr, seg, side
from scenes.redraws._sf import bolt

DESCRIPTION = "A breaker panel with its door swung open shows two rows of breakers, one tripped to off in bold."


def draw(s):
    blk(s, 0, -16, 0, 72, 16, 104, 2)
    fr = front(0, 0, 0)
    rr(s, fr, 4, 4, 64, 96, 2, DETAIL)
    blk(s, 22, 0, 78, 28, 4, 16, 1.5)
    s.box(31, 4, 84, 10, 5, 4, 1)
    for col, x in enumerate((10, 40)):
        s.line([(x - 2, .1, 8), (x - 2, .1, 72)], DETAIL)
        for k in range(6):
            z = 10 + k*10.5
            tripped = (col, k) == (1, 3)
            blk(s, x, 0, z, 22, 3, 8, 1, BOLD if tripped else EDGE)
            if tripped:
                s.box(x + 8, 3, z + .5, 6, 5, 3, .8, BOLD)
            else:
                s.box(x + 8, 3, z + 4.5, 6, 5, 3, .8, EDGE)
    door = side(0, 64, 0)
    s.face([(0, 0, 0), (0, 64, 0), (0, 64, 104), (0, 0, 104)], EDGE)
    s.line([(-2, 0, 104), (-2, 64, 104), (-2, 64, 0)], DETAIL)
    rr(s, door, 6, 6, 52, 92, 2, DETAIL)
    rr(s, door, 16, 60, 32, 26, 1.5, EDGE)
    bolt(s, lambda u, v: door(32 + u, 73 + v), 9, EDGE)
    for k in range(4):
        seg(s, door, [(16, 18 + k*7), (48, 18 + k*7)])
