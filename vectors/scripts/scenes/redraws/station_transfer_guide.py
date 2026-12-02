from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "A wall transit map on its frame shows two rail lines meeting at a shared ring-marked station, with a bold transfer arrow between them."


def draw(s):
    b = front(s, 0, 0, 0)
    b.plate([(0, 0), (150, 0), (150, 104), (0, 104)], 6)
    b.rect(5, 5, 140, 94, 2, DETAIL)
    l1 = [(12, 80), (50, 80), (76, 54), (138, 54)]
    l2 = [(30, 14), (76, 54), (100, 88)]
    b.line(l1, EDGE)
    b.line(l2, EDGE)
    for x, v in ((12, 80), (50, 80), (110, 54), (138, 54), (30, 14), (53, 34), (100, 88)):
        b.circle(x, v, 2.6, DETAIL)
    b.circle(76, 54, 6, BOLD)
    b.circle(76, 54, 3, BOLD)
    b.line([(56, 40), (70, 48)], BOLD)
    b.line([(64, 48), (70, 48), (68, 42)], BOLD)
