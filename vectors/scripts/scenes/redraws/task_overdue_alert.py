from scenes.redraws._kit import warning
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, clipboard

DESCRIPTION = "A task clipboard shows an empty checkbox and a boxed calendar field with the due date marked, beside a warning triangle."


def draw(s):
    p = clipboard(s, 0, 0, 0, 86, 112)
    p.rect(10, 74, 14, 14, 2.5, EDGE)
    p.line([(30, 84), (72, 84)], EDGE)
    p.line([(30, 77), (60, 77)], DETAIL)
    p.rect(10, 22, 60, 42, 2, EDGE)
    p.line([(10, 54), (70, 54)], DETAIL)
    p.grid(14, 26, 52, 24, 5, 3, GUIDE)
    p.rect(45, 34, 10.4, 8, 1, BOLD)
    warning(s, 104, 16, 0, 34)
