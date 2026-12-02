from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A flip-chart easel shows a getting-started checklist with one task ticked and two empty boxes below it.'


def draw(s):
    for x, y in ((6, 0), (94, 0)):
        s.tube([(x, y + 14, 0), (x, y - 4, 120)], 2)
    s.tube([(50, -30, 0), (50, -4, 110)], 2)
    f = lean(s, 0, 8, 26, 9)
    f.plate(rr(100, 100, 2), 3)
    f.rect(4, 4, 92, 92, 1, EDGE)
    for k in range(4):
        f.circle(14 + k*24, 92, 1.6, DETAIL)
    f.rules(12, 82, [50, 34], 7)
    for i in range(3):
        checkbox(f, 12, 54 - i*18, 10, i == 0, BOLD if i == 0 else EDGE, BOLD)
        f.rules(30, 61 - i*18, [52, 36], 5)
    s.face([(0, 4, 26), (100, 4, 26), (100, 14, 26), (100, 14, 30), (0, 14, 30)]) if False else None
    block(s, -2, 8, 24, 104, 8, 4)
