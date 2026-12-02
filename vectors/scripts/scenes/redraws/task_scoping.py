from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, clipboard

DESCRIPTION = "A clipboard checklist has a bold bracket grouping its first three tasks apart from the two below."


def draw(s):
    p = clipboard(s, 0, 0, 0, 86, 116)
    for i in range(5):
        v = 84 - i*15
        p.rect(18, v - 4, 9, 9, 2, EDGE if i < 3 else DETAIL)
        p.rules(32, v + 2, [36, 24], 4, DETAIL if i < 3 else GUIDE)
    p.line([(13, 89), (9, 89), (9, 50), (13, 50)], BOLD)
    p.line([(9, 69.5), (6, 69.5)], BOLD)
