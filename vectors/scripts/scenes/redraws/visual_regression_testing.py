from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, top

DESCRIPTION = "Two screenshot prints of the same layout lie side by side on a light box, a dashed outline circling the changed button on one."


def shot(s, x, changed):
    p = top(s, x, 88, 10)
    p.plate([(0, 0), (66, 0), (66, 78), (0, 78)], .8)
    p.line([(0, 70), (66, 70)], DETAIL)
    for i in range(3):
        p.circle(4 + i*4, 74, 1, DETAIL)
    p.rect(6, 40, 54, 24, 2, EDGE)
    p.rules(6, 32, [44, 36], 5, GUIDE)
    p.rect(8 if not changed else 12, 8, 24, 9, 3, BOLD if changed else EDGE)
    p.rect(38, 8, 20, 9, 3, DETAIL)
    if changed:
        p.rect(6, 4, 32, 17, 4, BOLD, dashed=True)


def draw(s):
    s.box(-6, 0, 0, 160, 96, 10, 4)
    f = front(s, -6, 96, 0)
    f.rect(6, 3, 30, 4, 2, DETAIL)
    top(s, -6, 96, 10).grid(4, 4, 152, 88, 8, 4, GUIDE)
    shot(s, 4, False)
    shot(s, 80, True)
