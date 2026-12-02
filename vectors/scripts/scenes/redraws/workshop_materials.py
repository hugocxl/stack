from geometry import rounded
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod, top

DESCRIPTION = "A materials tray holds a stack of gridded template sheets, a sticky-note pad and two markers ready for participants."


def draw(s):
    s.box(0, 0, 0, 150, 90, 14, 3)
    s.line([(x, y, 14) for x, y in rounded(5, 5, 140, 80, 2)] + [(rounded(5, 5, 140, 80, 2)[0][0], rounded(5, 5, 140, 80, 2)[0][1], 14)], DETAIL)
    for k in range(4):
        sheet = top(s, 12 - k*.0, 78, 6 + k*2.2)
        sheet.plate([(0, 0), (80, 0), (80, 66), (0, 66)], 2.2 if k < 3 else 1)
    sheet.grid(8, 8, 64, 44, 4, 3, DETAIL)
    sheet.rect(8, 56, 30, 5, 1.5, BOLD)
    s.box(104, 46, 6, 30, 30, 14, 1)
    pad = top(s, 104, 76, 20)
    pad.rules(5, 22, [18, 14], 5)
    for y, ink in ((24, EDGE), (34, EDGE)):
        rod(s, (100, y, 10), (140, y, 10), 3.6, ink)
        rod(s, (140, y, 10), (146, y, 10), 2.4, ink)
