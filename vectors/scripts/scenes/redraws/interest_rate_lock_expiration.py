from scenes.redraws._s4 import *

DESCRIPTION = "A closed padlock stamped with a percent sign stands beside a small hourglass that is running out."


def draw(s):
    body = padlock(s, 0, 0, 0, 60, 52, 18, mark_=False)
    percent(s, body, 30, 30, 9, BOLD)
    circle(s, body, 30, 11, 2.4, EDGE)
    x, y = 92, -6
    s.box(x - 15, y - 15, 0, 30, 30, 4, 2)
    s.box(x - 15, y - 15, 52, 30, 30, 4, 2)
    for dx, dy in ((-11, -11), (11, -11), (-11, 11), (11, 11)):
        if (dx, dy) != (-11, -11):
            s.tube([(x + dx, y + dy, 4), (x + dx, y + dy, 52)], 1.2)
    turned(s, [(10, 4), (9, 10), (3, 26), (3, 30), (9, 46), (10, 52)], x, y, 0, steps=4)
    turned(s, [(9.5, 4), (8.5, 9), (2, 14)], x, y, 0, BOLD, steps=3)
    s.line([(x + 1, y + 1, 26), (x + 1, y + 1, 14)], BOLD)
    s.ellipse(x, y, 42, 6, 6, DETAIL)
