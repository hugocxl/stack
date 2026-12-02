from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, rod, top

DESCRIPTION = "A spiral-bound transcript lies flat with a speaker-label column beside its lines of dialogue, and a down-arrow badge stands at its corner."


def draw(s):
    s.box(0, 0, 0, 96, 124, 3, 2)
    page = top(s, 0, 124, 3)
    page.plate([(0, 0), (96, 0), (96, 116), (0, 116)], 1.5)
    for k in range(9):
        x = 8 + k*10
        rod(s, (x, 6, 6), (x, 12, 6), 2.6)
    page.rect(8, 100, 34, 8, 1.5, EDGE)
    for i in range(8):
        v = 88 - i*10
        page.rect(8, v - 2.5, 14, 5, 1.5, BOLD if i == 3 else DETAIL)
        page.line([(28, v), (28 + (56 if i % 3 else 40), v)], DETAIL)
    badge(s, "down", 96, 128, 14, 12)
