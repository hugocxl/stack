from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "A rack server has two endpoint ports keyed by one dot and two dots, and a request cable is plugged into the two-dot port."


def draw(s):
    s.box(0, 0, 0, 150, 70, 30, 2)
    s.box(0, 0, 30, 150, 70, 30, 2)
    for z in (0, 30):
        f = front(s, 0, 70, z)
        f.rect(6, 6, 46, 18, 1.5, DETAIL)
        for i in range(8):
            f.line([(10 + i*5, 9), (10 + i*5, 21)], GUIDE)
        f.circle(140, 15, 2, DETAIL)
    f = front(s, 0, 70, 30)
    for i, x in enumerate((66, 100)):
        f.rect(x, 8, 24, 14, 2, EDGE)
        f.rect(x + 4, 11, 16, 8, 1, DETAIL)
        for k in range(i + 1):
            f.circle(x + 10 + k*5 - i*2.5, 26, 1.3, BOLD)
    s.box(102, 70, 39, 20, 16, 10, 2, BOLD)
    rod(s, (112, 86, 44), (112, 120, 44), 3, BOLD)
