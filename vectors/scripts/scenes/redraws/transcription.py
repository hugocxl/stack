from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, lean, turned

DESCRIPTION = "A desk microphone stands beside a transcript sheet in a holder, three bold lines already typed out."


def draw(s):
    s.box(40, -10, 0, 90, 26, 10, 3)
    sheet = lean(s, 46, 8, 8, 14)
    sheet.plate([(0, 0), (78, 0), (78, 100), (0, 100)], 1.2)
    for i in range(10):
        v = 88 - i*8
        sheet.line([(8, v), (14, v)], DETAIL)
        ink = BOLD if i < 3 else GUIDE
        sheet.line([(20, v), (20 + (50 if i % 3 != 2 else 34), v)], ink)
    turned(s, [(20, 0), (20, 3), (16, 5), (3, 6), (2.6, 30), (.01, 30)], 22, 44, 0)
    turned(s, [(.01, 28), (8, 30), (11, 38), (11, 58), (8, 66), (.01, 68)], 22, 44, 6)
    for z in (44, 50, 56, 62):
        s.ellipse(22, 44, z + 6, 10.6, 10.6, DETAIL, -45, 135)
    s.ellipse(22, 44, 40, 11, 11, BOLD, -45, 135)
