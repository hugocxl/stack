from scenes.redraws._s4 import *

DESCRIPTION = "An invitation card stands fully out of its open envelope, its reply box ticked."


def draw(s):
    pocket, letter = envelope(s, 0, 0, 0, 120, 74, True, 112, BOLD)
    star(s, letter, 54, 100, 5, EDGE)
    lines(s, letter, 26, 90, [56, 40], 7, DETAIL)
    rect(s, letter, 20, 74, 10, 10, 1.5, EDGE)
    mark(s, letter, "check", 25, 79, 4.5, BOLD)
    lines(s, letter, 36, 79, [40], 6)
