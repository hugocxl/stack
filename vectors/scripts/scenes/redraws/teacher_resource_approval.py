from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, closed_book, front

DESCRIPTION = "A tabbed teaching resource binder lies closed with a mortarboard on its cover and colored index tabs along its edge, with a check badge."


def draw(s):
    c = closed_book(s, 0, 0, 0, 96, 124, 22)
    c.loop([(30, 92), (50, 100), (70, 92), (50, 84)], EDGE)
    c.line([(38, 89), (38, 82), (50, 78), (62, 82), (62, 89)], EDGE)
    c.rect(22, 30, 52, 24, 2, DETAIL)
    c.rules(28, 46, [40, 30], 7)
    for k in range(4):
        f = front(s, 96, 0, 0)
        s.box(96, 16 + k*26, 4 + (k % 2)*6, 10, 18, 8, 1.5, BOLD if k == 1 else EDGE)
    badge(s, "check", 50, 128, 26, 12)
