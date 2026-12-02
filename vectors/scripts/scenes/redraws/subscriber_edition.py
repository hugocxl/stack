from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, closed_book

DESCRIPTION = "A perfect-bound magazine lies on the desk with a landscape cover and masthead, and a lock badge stands at its outer edge."


def draw(s):
    c = closed_book(s, 0, 0, 0, 96, 126, 8)
    c.rect(10, 104, 60, 14, 1.5, BOLD)
    c.rect(10, 34, 76, 62, 2, EDGE)
    c.line([(10, 34), (34, 64), (50, 50), (66, 74), (86, 46)], DETAIL)
    c.circle(72, 82, 5, DETAIL)
    c.rules(10, 24, [50, 36], 6)
    badge(s, "lock", 100, 70, 12, 12)
