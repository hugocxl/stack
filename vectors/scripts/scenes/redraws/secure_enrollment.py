from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import line, rrect
from scenes.redraws._s7 import phone_dock

DESCRIPTION = "A docked smartphone shows a setup shield above a three-step progress strip, with a plus badge as the device enrols."


def draw(s):
    screen = phone_dock(s)
    line(s, screen, [(19, 64), (11, 61), (11, 52), (14, 46), (19, 43), (24, 46), (27, 52), (27, 61), (19, 64)], BOLD)
    line(s, screen, [(15, 53), (18, 50), (23, 56)], EDGE)
    for k in range(3):
        rrect(s, screen, 4 + k*10.5, 30, 9, 4, 2, BOLD if k < 2 else DETAIL)
    line(s, screen, [(6, 20), (32, 20)], DETAIL)
    line(s, screen, [(6, 14), (26, 14)], DETAIL)
    p = screen.at(38, 76, 4)
    badge(s, "plus", p[0], p[1], p[2], 11)
