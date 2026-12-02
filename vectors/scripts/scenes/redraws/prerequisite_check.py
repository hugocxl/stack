from geometry import BOLD
from scenes.redraws._s6 import badge, book, panel

DESCRIPTION = "Three course textbooks lie stacked with a bold bookmark ribbon, beside a check badge confirming readiness."


def draw(s):
    book(s, 0, 0, 0, 70, 92, 12)
    book(s, 6, 4, 12, 62, 84, 10)
    c = book(s, 10, 8, 22, 56, 76, 9)
    c.box(10, 10, 36, 22, 1.5)
    panel(s, 50, 84.5, 10, 5, 21, .5, 0, BOLD)
    badge(s, "check", 100, 84, 16, 13)
