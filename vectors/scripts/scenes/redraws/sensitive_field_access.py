from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, front, line, rrect

DESCRIPTION = "A long safe-deposit box with a key lock on its front shows a masked field of dots on its label slot, a padlock badge on its corner."


def deposit_box(s):
    s.box(0, 0, 0, 140, 50, 30, 3)
    s.box(-2, -2, 30, 144, 54, 4, 3)
    f = front(0, 50, 0)
    rrect(s, f, 10, 9, 50, 14, 2, EDGE)
    for k in range(7):
        circle(s, f, 17 + k*6, 16, 1.4, BOLD)
    circle(s, f, 110, 16, 6, EDGE)
    line(s, f, [(110, 13), (110, 19)], EDGE)
    s.box(124, 50, 12, 10, 4, 6, 1.5)
    return f


def draw(s):
    deposit_box(s)
    badge(s, "lock", 146, 30, 40, 13)
