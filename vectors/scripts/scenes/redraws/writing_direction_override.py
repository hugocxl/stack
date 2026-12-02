from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arrow2, front, lean, top

DESCRIPTION = "A copy holder leans a page of right-aligned lines above its ledge, where a long left-pointing direction key is pressed."


def draw(s):
    s.box(0, -30, 0, 130, 50, 10, 3)
    page = lean(s, 6, 0, 10, 16)
    page.plate([(0, 0), (118, 0), (118, 90), (0, 90)], 3)
    for i in range(7):
        w = (80, 60, 92, 50, 74, 88, 40)[i]
        page.line([(110 - w, 80 - i*10), (110, 80 - i*10)], DETAIL if i else EDGE)
    ledge = top(s, 0, 20, 10)
    k = ledge.key(16, 3, 98, 12, 3, 3, BOLD)
    arrow2(k, [(106, 9), (24, 9)], BOLD, 4)
