from geometry import oval
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, rod, top

DESCRIPTION = "A stapled trade-services contract lies flat with an embossed wrench seal above its terms and signature line, a pen resting across it."


def draw(s):
    for k in range(3):
        sheet = top(s, -k*1.5, 120 + k*1.5, k*1.2)
        sheet.plate([(0, 0), (88, 0), (88, 120), (0, 120)], 1.2)
    sheet.line([(6, 116), (12, 110)], EDGE)
    seal = sheet.at(0, 0, 0)
    sl = seal.raised(oval(44, 92, 14, 14, 0, 360, 40)[:-1], 1.4)
    sl.circle(44, 92, 11, DETAIL)
    sl.loop([(37, 86), (40, 83), (47, 90), (50, 89), (52, 93), (50, 96), (48, 94), (46, 96), (48, 99), (44, 99), (42, 96), (43, 93), (37, 86)], BOLD)
    sheet.rules(10, 70, [68, 60, 68, 52, 64, 40], 6)
    sheet.line([(10, 16), (50, 16)], DETAIL)
    sheet.line([(12 + t, 19 + 3*((t*5) % 7 > 3)) for t in range(0, 30, 2)], EDGE)
    rod(s, (20, 40, 6), (96, 40, 6), 2.6, BOLD)
    rod(s, (96, 40, 6), (104, 40, 6), 1.6)
