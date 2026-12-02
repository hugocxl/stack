from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, ring_plate, top

DESCRIPTION = "A punched merchandise tag on a loop of string hooks over the upper corner of a document lying flat."


def draw(s):
    p = top(s, 0, 120, 0)
    p.plate([(0, 0), (92, 0), (92, 120), (0, 120)], 1.2)
    p.rect(8, 100, 40, 8, 1.5, EDGE)
    p.rules(8, 88, [70, 60, 76, 50, 70, 64, 40, 60], 9, DETAIL)
    t = top(s, 70, 150, 2)
    t.plate([(0, 0), (40, 0), (40, 30), (28, 40), (12, 40), (0, 30)], 2, BOLD)
    ring_plate(t.at(0, 0, 0), 20, 32, 4, 1.6, 1)
    t.rules(6, 20, [26, 18], 6)
    s.line([(90, 118, 4), (84, 104, 3), (86, 96, 2)], EDGE)
