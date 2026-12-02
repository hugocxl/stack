from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, dotgrid, front, slots, top

DESCRIPTION = "A Wi-Fi router stands with its antennas raised and status lights on again, under a check badge."


def draw(s):
    for x, ang in ((14, -8), (46, 0), (78, 8)):
        s.tube([(x, 6, 12), (x + ang, 6, 66)], 2.2, BOLD if x == 46 else EDGE)
        blk(s, x - 4, 2, 10, 8, 8, 4, 2)
    blk(s, 0, 0, 0, 92, 54, 12, 6)
    dotgrid(s, top(0, 0, 12), 20, 14, 14, 4, 4, .6)
    fr = front(0, 54, 0)
    for k in range(5):
        circ(s, fr, 30 + k*8, 6, 1.2, BOLD if k < 4 else DETAIL, n=12)
    badge(s, "check", 92, 56, 28, 11)
