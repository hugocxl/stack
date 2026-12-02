from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, smartphone

DESCRIPTION = "A landscape tablet stands behind a smartphone in a desk stand, the two devices sharing a check badge at their front corner."


def draw(s):
    s.box(-30, -46, 0, 130, 14, 5, 3)
    tab = front(s, -30, -34, 5)
    tab.plate(__import__("geometry").rounded(0, 0, 130, 86, 8), 6)
    tab.rect(5, 5, 120, 76, 5, DETAIL)
    tab.rect(12, 12, 30, 24, 2, GUIDE)
    tab.rect(48, 12, 30, 24, 2, GUIDE)
    tab.rules(12, 70, [50, 34], 6, GUIDE)
    g = smartphone(s, 64, 20, 0, 44, 84)
    g.rules(8, 66, [22, 16], 5, DETAIL)
    g.rect(8, 10, 22, 22, 3, GUIDE)
    badge(s, "check", 108, 26, 18, 12)
