from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A lidded archive box holds a filed invoice folder whose exposed total is stamped paid with a bold check.'


def draw(s):
    close = tray(s, 0, 0, 0, 110, 70, 44)
    for k in range(4):
        fd = front(s, 6, 14 + k*12, 2)
        fd.plate([(0, 0), (98, 0), (98, 44), (60, 44), (58, 48), (40, 48), (38, 44), (0, 44)], .8)
    iv = front(s, 14, 66, 10)
    iv.plate(rr(70, 52, 1), .8, BOLD)
    iv.rules(6, 46, [24, 16], 5)
    iv.line([(6, 40), (6, 40)], DETAIL)
    for k in range(3):
        iv.line([(6, 36 - k*6), (40, 36 - k*6)], DETAIL)
        iv.line([(52, 36 - k*6), (62, 36 - k*6)], DETAIL)
    iv.line([(44, 14), (64, 14)], EDGE)
    close()
    f = front(s, 0, 70, 0)
    f.rect(42, 30, 26, 8, 4, EDGE)
    f.rect(8, 8, 30, 14, 1, DETAIL)
    lid = block(s, -3, -36, 0, 116, 34, 10)
    badge(s, "check", 96, 76, 38, 11)
