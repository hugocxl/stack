from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod, turned

DESCRIPTION = "A flared notification bell hangs from a wall bracket with its clapper showing below the rim, and carries an X badge on its lower-right rim."


def bell(s, state):
    plate = front(s, -16, -46, 70)
    plate.plate([(0, 0), (32, 0), (32, 66), (0, 66)], 4)
    for v in (8, 58):
        plate.circle(16, v, 2, DETAIL)
    rod(s, (0, -46, 120), (0, 0, 120), 3)
    rod(s, (0, 0, 120), (0, 0, 108), 4)
    turned(s, [(5, 0), (5, 4), (2, 8), (.01, 8)], 0, 0, 2)
    turned(s, [(44, 22), (42, 26), (34, 30), (28, 44), (26, 66), (20, 80), (10, 86), (.01, 87)], 0, 0, 22)
    s.ellipse(0, 0, 44, 44, 44, EDGE, -45, 135)
    s.ellipse(0, 0, 54, 32, 32, DETAIL, -45, 135)
    s.ellipse(0, 0, 90, 26, 26, GUIDE, -45, 135)
    badge(s, state, 56, 6, 34, 13)


def draw(s):
    bell(s, "x")
