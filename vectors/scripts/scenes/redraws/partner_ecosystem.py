from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Three small office buildings stand around one shared hub on a plaza, each linked to it by a paved path.'


def draw(s):
    b = slab(s, 0, 0, 0, 160, 150, 4, 8)
    t = b.top
    cx, cy = 80, 75
    for x, y in ((30, 30), (130, 40), (60, 120)):
        t.line([(cx, 150 - cy), (x, 150 - y)], DETAIL)
    cyl(s, cx, cy, 4, 16, 14, BOLD, 10)
    cyl(s, cx, cy, 18, 8, 6, BOLD, 5)
    for x, y, h in ((30, 30, 50), (130, 40, 40), (60, 120, 34)):
        k = block(s, x - 14, y - 14, 4, 28, 28, h)
        for j in range(int(h//12)):
            k.front.rect(4, 6 + j*12, 8, 7, 0, DETAIL)
            k.front.rect(16, 6 + j*12, 8, 7, 0, DETAIL)
            k.side.rect(6, 6 + j*12, 16, 7, 0, GUIDE)
