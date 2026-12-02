from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arrow2, front, profile

DESCRIPTION = "Two profile cards stand overlapped in a desk card stand, a pair of opposed arrows raised on a key between their upper corners."


def draw(s):
    s.box(-10, -40, 0, 170, 60, 8, 3)
    for i, (x, y, ink) in enumerate(((0, -20, EDGE), (50, 10, BOLD))):
        c = front(s, x, y, 8)
        c.plate(rounded(0, 0, 90, 62, 5), 2, ink)
        profile(c, 22, 34, 13, ink)
        c.rules(44, 40, [36, 26], 7)
    k = front(s, 100, 14, 58).at(0, 0, 0)
    k.plate(rounded(0, 0, 40, 22, 5), 4)
    arrow2(k, [(8, 15), (32, 15)], BOLD, 4)
    arrow2(k, [(32, 7), (8, 7)], BOLD, 4)
