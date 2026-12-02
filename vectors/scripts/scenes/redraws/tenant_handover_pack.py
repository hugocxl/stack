from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, ring_plate

DESCRIPTION = "A tenant folder stands open with welcome papers inside and a house key tucked into its house-shaped front pocket."


def draw(s):
    back = front(s, 0, -8, 0)
    back.plate([(0, 0), (120, 0), (120, 96), (0, 96)], 3)
    for k in range(2):
        p = front(s, 8 + k*4, -4 + k*2, 4)
        p.plate([(0, 0), (100, 0), (100, 98 - k*6), (0, 98 - k*6)], .8)
    p.rules(8, 84, [60, 50], 7, DETAIL)
    pocket = front(s, 0, 6, 0)
    pocket.plate([(0, 0), (120, 0), (120, 44), (60, 70), (0, 44)], 2.4)
    pocket.rect(48, 0, 24, 30, 1.5, DETAIL)
    pocket.rules(14, 30, [24, 18], 6)
    k = front(s, 84, 10, 40)
    ring_plate(k, 0, 0, 8, 3, 2, BOLD)
    k.plate([(-2, -8), (2, -8), (2, -30), (6, -30), (6, -26), (2, -26), (2, -22), (6, -22), (6, -18), (2, -18), (-2, -18)][::-1], 2, BOLD)
