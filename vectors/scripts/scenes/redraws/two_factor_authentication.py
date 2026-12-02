from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, smartphone

DESCRIPTION = "A smartphone in a desk stand shows six passcode boxes, three filled, above a keypad, and carries a lock badge."


def draw(s):
    g = smartphone(s, 0, 0, 0, 52, 100)
    for k in range(6):
        g.rect(3 + k*7.4, 66, 6, 9, 1.5, BOLD if k < 3 else DETAIL)
        if k < 3:
            g.circle(6 + k*7.4, 70.5, 1.2, BOLD)
    for j in range(4):
        for i in range(3):
            g.circle(11 + i*12, 50 - j*11, 3.6, DETAIL)
    g.rules(10, 84, [26], 4, GUIDE)
    badge(s, "lock", 64, 2, 92, 12)
