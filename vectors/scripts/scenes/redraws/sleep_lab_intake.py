from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, clipboard

DESCRIPTION = "A sleep-study intake clipboard shows a bed pictogram above the ruled fields of its form."


def draw(s):
    p = clipboard(s, 0, 0, 0, 86, 112)
    p.line([(16, 66), (16, 84)], BOLD)
    p.line([(16, 72), (70, 72), (70, 66)], BOLD)
    p.rect(20, 74, 12, 6, 2, BOLD)
    p.line([(34, 74), (68, 74), (68, 72)], EDGE)
    for i in range(4):
        v = 54 - i*11
        p.line([(10, v), (26, v)], DETAIL)
        p.rect(30, v - 3, 46, 7, 1.5, DETAIL)
