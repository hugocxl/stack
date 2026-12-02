from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A tablet lies flat with a large round touch target at its centre and two contact ripples spreading from it."


def draw(s):
    tab = top(s, 0, 100, 0)
    tab.plate([(x, y) for x, y in __import__("geometry").rounded(0, 0, 140, 100, 9)], 5)
    tab.rect(6, 6, 128, 88, 4, DETAIL)
    tab.rules(16, 82, [34, 26], 6, GUIDE)
    for i in range(3):
        tab.rect(16 + i*12, 14, 8, 8, 2, GUIDE)
    tab.circle(84, 46, 31, DETAIL)
    tab.circle(84, 46, 22, EDGE)
    target = tab.key(84 - 13, 46 - 13, 26, 26, 1.6, 13)
    target.circle(84, 46, 6, BOLD)
