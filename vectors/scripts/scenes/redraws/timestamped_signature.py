from scenes.redraws._s9 import BOLD, DETAIL, EDGE, top, turned

DESCRIPTION = "A rubber date stamp stands on a signed contract beside the clock impression it left at the end of the signature line."


def draw(s):
    sheet = top(s, 0, 110, 0)
    sheet.plate([(0, 0), (86, 0), (86, 110), (0, 110)], 1.5)
    sheet.rules(10, 96, [50, 66, 60, 66, 40], 7)
    sheet.line([(10, 22), (52, 22)], DETAIL)
    sheet.line([(12 + t, 25 + 4*((t*7) % 9 > 4) - 2*((t*3) % 5 > 2)) for t in range(0, 34, 2)], EDGE)
    sheet.rect(56, 16, 22, 14, 2, BOLD)
    sheet.circle(67, 23, 4.5, BOLD)
    sheet.line([(67, 26), (67, 23), (69.5, 21.5)], BOLD)
    # the stamp, lifted off its impression
    s.box(52, 26, 0, 30, 20, 3, 2)
    s.box(56, 29, 3, 22, 14, 14, 2)
    turned(s, [(4, 0), (3.2, 8), (3.4, 16), (7.5, 22), (8, 26), (6, 30), (.01, 31)], 67, 36, 17)
