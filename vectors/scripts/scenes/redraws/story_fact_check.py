from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, magnifier, top

DESCRIPTION = "A magnifying glass lies on a typeset news article, its lens enlarging a single bold sentence between the columns of text."


def draw(s):
    p = top(s, 0, 120, 0)
    p.plate([(0, 0), (110, 0), (110, 120), (0, 120)], 1.2)
    p.rect(6, 100, 98, 12, 1.5, EDGE)
    p.rect(6, 64, 46, 30, 1.5, DETAIL)
    for c in (0, 1):
        for i in range(12 if c else 7):
            v = (90 if c else 56) - i*7
            p.line([(6 + c*52, v), (52 + c*52, v)], GUIDE)
    p.line([(58, 48), (104, 48)], BOLD)
    magnifier(p.at(0, 0, 8), 82, 48, 18, -90, 28)
