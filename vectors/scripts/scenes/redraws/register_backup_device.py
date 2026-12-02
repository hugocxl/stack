from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, line, rrect
from scenes.redraws._s7 import phone_dock

DESCRIPTION = "A smartphone leans in a desk dock showing a pairing code and a trusted-devices list, a plus badge at its upper corner."


def draw(s):
    screen = phone_dock(s)
    line(s, screen, [(6, 66), (26, 66)], EDGE)
    for k in range(4):
        rrect(s, screen, 5 + k*7.5, 50, 6, 9, 1.5, BOLD)
    for v in (34, 22):
        rrect(s, screen, 4, v - 4, 30, 9, 2, DETAIL)
        circle(s, screen, 9, v + .5, 2, EDGE)
        line(s, screen, [(14, v + .5), (28, v + .5)], DETAIL)
    p = screen.at(38, 76, 4)
    badge(s, "plus", p[0], p[1], p[2], 11)
