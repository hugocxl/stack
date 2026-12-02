from scenes.redraws._s4 import *

DESCRIPTION = "An open dictionary has one term underlined on its page and a definition card standing up out of the gutter."


def draw(s):
    left, right = book_open(s, 0, 0, 0, 170, 110, 7)
    lines(s, left, 10, 96, [54, 62, 48, 60, 58, 40, 62, 50, 56, 36], 8)
    lines(s, right, 10, 96, [60, 52, 62], 8)
    s.line([right(10, 72), right(36, 72)], EDGE)
    s.line([right(10, 69.5), right(36, 69.5)], BOLD)
    lines(s, right, 40, 72, [24], 8)
    lines(s, right, 10, 64, [56, 62, 44, 60, 52, 58], 8)
    c = F(70, 52, 10)
    slab(s, c, squircle(56, 62, 3), 1, BOLD)
    rect(s, c, 6, 48, 22, 7, 2, EDGE)
    lines(s, c, 6, 38, [42, 36, 44, 28], 7)
