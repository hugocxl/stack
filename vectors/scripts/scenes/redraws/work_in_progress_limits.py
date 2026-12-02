from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front

DESCRIPTION = "A wall kanban board has three columns; the middle column's three slots are all filled with task cards under a three-notch limit rail."


def draw(s):
    b = front(s, 0, 0, 0)
    b.plate([(0, 0), (150, 0), (150, 110), (0, 110)], 6)
    for x in (50, 100):
        b.line([(x, 4), (x, 98)], DETAIL)
    for c in range(3):
        b.rect(6 + c*50, 99, 38, 6, 1.5, DETAIL)
    rail = b.at(0, 0, 0).raised([(54, 88), (96, 88), (96, 94), (54, 94)], 2.4, BOLD)
    for k in range(3):
        rail.circle(62 + k*13, 91, 1.6, BOLD)
    for k in range(3):
        n = b.at(0, 0, 0).raised([(56, 60 - k*26), (94, 60 - k*26), (94, 82 - k*26), (56, 82 - k*26)], 1.4, EDGE)
        n.rules(60, 76 - k*26, [26, 18], 5)
    for c, n in ((0, 2), (2, 1)):
        for k in range(n):
            q = b.at(0, 0, 0).raised([(6 + c*50, 60 - k*26), (44 + c*50, 60 - k*26), (44 + c*50, 82 - k*26), (6 + c*50, 82 - k*26)], 1.4)
            q.rules(10 + c*50, 76 - k*26, [24, 16], 5, GUIDE)
