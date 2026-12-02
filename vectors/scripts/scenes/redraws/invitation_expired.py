from scenes.redraws._s4 import *

DESCRIPTION = "An invitation card sits low in its open envelope, its reply box empty, beside a small hourglass that has run out."


def draw(s):
    pocket, letter = envelope(s, 0, 0, 0, 120, 74, True, 78, EDGE)
    star(s, letter, 54, 70, 5, DETAIL)
    lines(s, letter, 26, 60, [56], 7, DETAIL)
    x, y = 150, 20
    s.box(x - 14, y - 14, 0, 28, 28, 4, 2)
    s.box(x - 14, y - 14, 50, 28, 28, 4, 2)
    for dx, dy in ((11, -11), (-11, 11), (11, 11)):
        s.tube([(x + dx, y + dy, 4), (x + dx, y + dy, 50)], 1.2)
    turned(s, [(9, 4), (8, 10), (2.6, 25), (2.6, 29), (8, 44), (9, 50)], x, y, 0, steps=4)
    turned(s, [(8.6, 4), (7.6, 10), (4, 16)], x, y, 0, BOLD, steps=3)
