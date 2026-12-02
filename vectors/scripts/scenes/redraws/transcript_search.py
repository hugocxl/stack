from scenes.redraws._s9 import BOLD, DETAIL, EDGE, front, magnifier

DESCRIPTION = "A loupe stands over an upright transcript page and frames the highlighted line it found."


def draw(s):
    page = front(s, 0, 0, 0)
    s.box(-6, -14, 0, 104, 20, 6, 3)
    page.plate([(0, 0), (92, 0), (92, 116), (0, 116)], 2)
    for i in range(12):
        v = 104 - i*8
        page.line([(8, v), (16, v)], DETAIL)
        if i != 6:
            page.line([(22, v), (22 + (60 if i % 3 else 46), v)], DETAIL)
    page.rect(20, 52 - 3, 62, 6, 1.5, BOLD)
    loupe = front(s, 0, 22, 0)
    magnifier(loupe, 50, 52, 20, -90, 28)
