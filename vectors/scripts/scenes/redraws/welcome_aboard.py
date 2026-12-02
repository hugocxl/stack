from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, front, rod, top

DESCRIPTION = "A panelled door swings open in its frame beneath a porch light, and a welcome mat lies at the threshold."


def draw(s):
    fr = front(s, 0, 0, 0)
    fr.plate([(-10, 0), (0, 0), (0, 112), (62, 112), (62, 0), (72, 0), (72, 122), (-10, 122)], 12)
    s.box(-10, -12, 0, 82, 12, 3, .5)
    door = Frame(s, (62, 0, 0), (0, 1, 0), (0, 0, 1))
    door.plate([(0, 0), (60, 0), (60, 110), (0, 110)], 4)
    for v in (12, 62):
        door.rect(8, v, 44, 40, 2, DETAIL)
        door.rect(12, v + 4, 36, 32, 2, GUIDE)
    rod(s, (62, 50, 56), (66, 50, 56), 1.4)
    rod(s, (66, 50, 56), (66, 58, 56), 1.4, BOLD)
    lamp = front(s, 76, 2, 92)
    lamp.plate([(0, 0), (12, 0), (12, 18), (0, 18)], 8)
    lamp.rect(2, 3, 8, 12, 1, DETAIL)
    mat = top(s, 2, 50, 0)
    mat.plate([(0, 0), (58, 0), (58, 34), (0, 34)], 2, BOLD)
    mat.rect(4, 4, 50, 26, 3, DETAIL)
    for k in range(5):
        mat.line([(10 + k*9, 8), (10 + k*9, 26)], GUIDE)
