from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, rod, top

DESCRIPTION = "A clinical summary sheet lies in an open medical report binder, a cross in its header above ruled findings."


def draw(s):
    s.box(0, 0, 0, 150, 116, 3, 3)
    pg = top(s, 4, 112, 3)
    pg.plate([(0, 0), (66, 0), (66, 108), (0, 108)], 1.2)
    pg.rules(8, 96, [50, 40, 50, 30, 46, 50, 36, 44, 30], 9, GUIDE)
    rod(s, (74, 4, 5), (74, 112, 5), 3)
    sh = top(s, 80, 112, 3)
    sh.plate([(0, 0), (66, 0), (66, 108), (0, 108)], 1.2)
    sh.loop([(8, 90), (14, 90), (14, 84), (20, 84), (20, 90), (26, 90), (26, 96), (20, 96), (20, 102), (14, 102), (14, 96), (8, 96)], BOLD)
    sh.rules(32, 98, [26, 20], 6)
    for i in range(5):
        v = 72 - i*12
        sh.rect(8, v - 3, 6, 6, 1, DETAIL)
        sh.line([(20, v), (56, v)], DETAIL)
