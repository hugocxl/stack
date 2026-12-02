from scenes.redraws._kit import arrow
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "Three keycap tiles sit on a control tray; dashed focus rings trace the first two and a bold solid ring holds the active third, joined by arrows."


def draw(s):
    tray = top(s, 0, 70, 0)
    tray.plate(__import__("geometry").rounded(0, 0, 170, 70, 6), 6)
    for i in range(3):
        x = 12 + i*54
        last = i == 2
        tray.rect(x - 4, 16, 44, 38, 7, BOLD if last else DETAIL, dashed=not last)
        k = tray.key(x, 20, 36, 30, 5, 4, BOLD if last else EDGE)
        k.rules(x + 6, 40, [20, 14], 5, DETAIL)
    for i in range(2):
        x = 12 + i*54 + 40
        tray.line([(x + 1, 35), (x + 10, 35)], EDGE)
        tray.line([(x + 7, 38), (x + 10, 35), (x + 7, 32)], EDGE)
