from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A city-hall payment kiosk shows a civic building on its tilted screen above a card slot, a keypad and a coin tray.'


def draw(s):
    b = block(s, 0, 0, 0, 60, 46, 84)
    f = b.front
    f.rect(10, 14, 40, 12, 2, EDGE)
    f.rect(14, 18, 32, 4, 1, DETAIL)
    f.rect(18, 40, 24, 3, 1, EDGE)
    for i in range(3):
        for j in range(3):
            f.rect(16 + i*10, 52 + j*8, 8, 6, 1.2, DETAIL)
    b.side.slots(8, 20, 10, 40, 3.4)
    a = radians(36)
    sc = F(s, (0, 46, 84), (1, 0, 0), (0, -sin(a), cos(a)))
    sc.plate(rr(60, 52, 4), 4)
    sc.rect(5, 5, 50, 42, 2, DETAIL)
    k = sc.at(30, 26)
    k.loop([(-14, 8), (0, 16), (14, 8)], BOLD)
    for u in (-10, -4, 4, 10):
        k.line([(u, -10), (u, 6)], BOLD)
    k.line([(-14, -10), (14, -10)], BOLD)
    k.line([(-14, 8), (14, 8)], BOLD)
