from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, line, rrect
from scenes.redraws._s7 import phone_dock

DESCRIPTION = "A smartphone leans in a desk dock listing trusted devices with one row struck out, an X badge at its upper corner."


def draw(s):
    screen = phone_dock(s)
    line(s, screen, [(6, 66), (26, 66)], EDGE)
    for i, v in enumerate((50, 36, 22)):
        rrect(s, screen, 4, v - 4, 30, 9, 2, BOLD if i == 1 else DETAIL)
        circle(s, screen, 9, v + .5, 2, EDGE)
        line(s, screen, [(14, v + .5), (28, v + .5)], DETAIL)
    line(s, screen, [(6, 36.5), (32, 36.5)], BOLD)
    p = screen.at(38, 76, 4)
    badge(s, "x", p[0], p[1], p[2], 11)
