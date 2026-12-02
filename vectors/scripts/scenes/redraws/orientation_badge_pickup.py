from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A welcome-desk tray holds rows of lanyard credentials, one lifted out with its looped strap under an outward arrow badge.'


def draw(s):
    close = tray(s, 0, 0, 0, 120, 70, 10)
    for i in range(4):
        for j in range(2):
            if (i, j) == (2, 0):
                continue
            c = front(s, 8 + i*28, 16 + j*30, 2)
            c.plate(rr(22, 26, 2), .8)
            c.rect(6, 10, 10, 10, 1.5, GUIDE)
    close()
    c = front(s, 60, 50, 40)
    c.plate(rr(30, 38, 3), 1.4, BOLD)
    c.rect(8, 14, 14, 14, 2, DETAIL)
    avatar(c, 15, 17, 10, EDGE)
    c.rect(11, 33, 8, 2.4, 1, DETAIL)
    c.rules(6, 8, [18], 4)
    s.line([(66, 50, 76), (75, 46, 108)], BOLD)
    s.line([(84, 50, 76), (75, 46, 108)], BOLD)
    s.tube([(75, 46, 108), (75, 46, 112)], 1.4, BOLD)
    badge(s, "arrow", 104, 56, 64, 11)
