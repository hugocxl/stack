from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A hardware pager strip carries previous and next chevron keys around three page keys, the current page key pressed and double-outlined.'


def draw(s):
    b = slab(s, 0, 0, 0, 160, 44, 8, 10)
    t = b.top
    for i, x in enumerate((10, 40, 70, 100, 130)):
        if i == 2:
            k = t.at(0, 0, -1).key(x, 10, 22, 24, 2.4, 4, BOLD)
            k.rect(x + 3, 13, 16, 18, 3, BOLD)
        else:
            k = t.key(x, 10, 22, 24, 3.2, 4)
        if i == 0:
            k.line([(x + 13, 16), (x + 8, 22), (x + 13, 28)], EDGE)
        elif i == 4:
            k.line([(x + 9, 16), (x + 14, 22), (x + 9, 28)], EDGE)
        else:
            k.circle(x + 11, 22, 1.4, DETAIL)
    b.front.slots(70, 2.5, 6, 3, 3)
