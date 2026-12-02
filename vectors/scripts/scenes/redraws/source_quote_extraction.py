from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arrow2, front, top

DESCRIPTION = "A source page lies flat with one marked passage, and a quotation card lifted above it carries the same passage with bold quote marks."


def draw(s):
    p = top(s, 0, 120, 0)
    p.plate([(0, 0), (90, 0), (90, 120), (0, 120)], 1.2)
    for i in range(11):
        v = 108 - i*9
        p.line([(8, v), (8 + (72 if i % 3 else 56), v)], GUIDE if i not in (5, 6) else BOLD)
    p.rect(5, 50, 80, 16, 2, EDGE)
    q = top(s, 40, 70, 46)
    q.plate([(0, 0), (90, 0), (90, 40), (0, 40)], 2.4, BOLD)
    q.line([(8, 30), (6, 26)], BOLD)
    q.line([(13, 30), (11, 26)], BOLD)
    q.rules(18, 28, [60, 50], 8, EDGE)
    s.line([(30, 60, 2), (30, 60, 30)], DETAIL, dashed=True)
