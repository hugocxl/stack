from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, front, leg, rr, seg, slab, squircle
from scenes.redraws.car_park_height_limit import car

DESCRIPTION = "A rental car waits beside a key-drop post whose open box holds its tagged key on a hook."


def draw(s):
    leg(s, 92, -6, 0, 50, 2)
    blk(s, 82, -12, 0, 20, 12, 2, 1)
    blk(s, 80, -14, 50, 24, 16, 26, 1.5)
    box = front(80, 2, 50)
    s.face([box(3, 3), box(21, 3), box(21, 23), box(3, 23)], DETAIL)
    s.face([(80, 2, 53), (80, 22, 53), (80, 22, 73), (80, 2, 73)], EDGE)
    s.tube([(92, -2, 70), (92, 2, 70)], .8, EDGE)
    s.line([(92, 2, 70), (92, 3, 64)], EDGE)
    tag = front(88, 3, 50)
    slab(s, tag, squircle(9, 12, 1.5), 1, BOLD)
    seg(s, tag, [(2, 4), (7, 4)], DETAIL)
    seg(s, tag, [(2, 7), (6, 7)], DETAIL)
    car(s)
