from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A keyboard with rows of keycaps has its at-sign key pressed down and outlined.'


def draw(s):
    b = slab(s, 0, 0, 0, 150, 56, 7, 5)
    t = b.top
    for j in range(4):
        off = (0, 3, 5, 8)[j]
        for i in range(13 - (j == 3)*2):
            x, y = 6 + off + i*10.4, 6 + j*11.2
            if (i, j) == (1, 3):
                k = t.at(0, 0, -1).key(x, y, 8.6, 9.2, 2, 1.6, BOLD)
                at_sign(k.at(0, 0, 0), x + 4.3, y + 4.6, 3.4, BOLD)
            elif j == 0 and i == 4:
                t.key(x, y, 8.6 + 41.6, 9.2, 2.6, 1.6)
            elif j == 0 and 4 < i < 9:
                continue
            else:
                t.key(x, y, 8.6, 9.2, 2.6, 1.6)
    b.front.slots(130, 2.5, 3, 2, 3)
