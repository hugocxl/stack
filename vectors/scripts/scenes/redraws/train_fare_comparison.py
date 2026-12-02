from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, side

DESCRIPTION = "A rail ticket machine's screen compares two fares marked by unequal groups of coins, above its coin slot and ticket tray."


def draw(s):
    s.box(0, 0, 0, 80, 50, 150, 3)
    s.box(-4, -4, 150, 88, 58, 8, 3)
    f = front(s, 0, 50, 0)
    f.rect(8, 132, 64, 12, 2, DETAIL)
    f.rect(14, 136, 24, 5, 1.5, EDGE)
    scr = f.at(0, 0, 0).raised([(8, 78), (72, 78), (72, 124), (8, 124)], 1, EDGE)
    for i, (n, ink) in enumerate(((2, BOLD), (4, EDGE))):
        v = 110 - i*20
        scr.rect(12, v - 7, 56, 14, 2, ink)
        scr.rect(16, v - 3, 10, 6, 1, DETAIL)
        for k in range(n):
            scr.circle(36 + k*7, v, 2.6, ink)
    for j in range(3):
        for i in range(3):
            f.key(10 + i*10, 52 - j*9, 7, 6, 1.4, 1.5)
    f.rect(48, 56, 20, 6, 2, EDGE)
    f.line([(52, 59), (64, 59)], DETAIL)
    f.rect(12, 12, 56, 18, 3, EDGE)
    f.rect(16, 16, 48, 8, 2, DETAIL)
