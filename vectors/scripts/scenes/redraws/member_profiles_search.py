from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A card-catalogue drawer slides out of a member index cabinet, one member profile card raised above the rest.'


def draw(s):
    b = block(s, 0, 0, 0, 96, 60, 52)
    for i in range(2):
        for j in range(2):
            if (i, j) != (1, 0):
                f = b.front.at(4 + i*46, 4 + j*24)
                f.rect(0, 0, 42, 20, 1.5, EDGE)
                f.rect(15, 12, 12, 4, 1, DETAIL)
                f.circle(21, 7, 1.6, DETAIL)
    b.front.rect(50, 4, 42, 20, 1.5, GUIDE)
    close = tray(s, 51, 30, 5, 40, 52, 18)
    for k in range(6):
        yy = 36 + k*7
        c = front(s, 54, yy, 7)
        if k == 3:
            c.plate(rr(34, 30, 2), .8, BOLD)
            c.rect(4, 8, 13, 16, 2, DETAIL)
            avatar(c, 10.5, 12, 11, EDGE)
            c.rules(20, 20, [10, 8], 5)
        else:
            c.plate(rr(34, 18, 2), .8)
    close()
    b2 = front(s, 51, 82, 5)
    b2.rect(14, 11, 12, 4, 1, EDGE)
