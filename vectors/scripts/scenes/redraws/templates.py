from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front

DESCRIPTION = "Three page proofs stand in a desk file sorter, each repeating the same ready-made layout of heading, image slot and text rows."


def draw(s):
    s.box(0, 0, 0, 100, 90, 8, 2)
    for k in range(3):
        y = 12 + k*26
        p = front(s, 6, y, 8)
        p.plate([(0, 0), (88, 0), (88, 96), (0, 96)], 1, BOLD if k == 2 else EDGE)
        p.rect(6, 80, 50, 8, 1.5, EDGE)
        p.rect(6, 40, 40, 32, 1.5, DETAIL)
        p.line([(6, 40), (20, 58), (30, 50), (46, 66)], GUIDE)
        p.rules(52, 70, [30, 24, 30, 20], 7, DETAIL)
        p.rules(6, 30, [76, 60], 7, GUIDE)
    s.box(0, 80, 0, 100, 10, 34, 1)
