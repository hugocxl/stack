from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "Two matching hanging folders hang side by side from one rail that branches from a single parent bracket."


def folder(s, x, ink):
    f = front(s, x, 20, 0)
    f.plate([(0, 0), (60, 0), (60, 62), (34, 62), (30, 68), (12, 68), (8, 62), (0, 62)], 3, ink)
    f.rect(12, 63, 16, 4, 1, DETAIL)
    f.rules(8, 50, [40, 30], 6, GUIDE)
    rod(s, (x - 4, 18, 64), (x + 64, 18, 64), 1.4)


def draw(s):
    rod(s, (-10, 18, 64), (150, 18, 64), 2.4)
    for x in (-10, 150):
        rod(s, (x, 18, 0), (x, 18, 64), 2.4)
        s.box(x - 8, 0, 0, 16, 36, 3, 1)
    rod(s, (70, 18, 64), (70, 18, 96), 2.4)
    s.box(56, 10, 96, 28, 16, 10, 2)
    folder(s, 4, EDGE)
    folder(s, 76, BOLD)
