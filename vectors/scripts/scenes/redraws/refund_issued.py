from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import line
from scenes.redraws._s7 import terminal

DESCRIPTION = "A payment card sits in the slot of a countertop card terminal whose screen confirms a return, with a back-arrow badge beside it."


def draw(s):
    screen = terminal(s)
    line(s, screen, [(24, 12), (12, 12)], BOLD)
    line(s, screen, [(16, 15.5), (12, 12), (16, 8.5)], BOLD)
    badge(s, "back", 62, 12, 22, 12)
