from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import in_tray, tray_front

DESCRIPTION = "A stack of report pages sits in a desk tray, the top sheet carrying a raised four-bar chart beside its ruled summary."


def draw(s):
    top = in_tray(s)
    line(s, top, [(6, 74), (34, 74)], EDGE)
    rows(s, top, 6, 66, (50, 44, 52), 6, DETAIL)
    for i, h in enumerate((12, 20, 16, 30)):
        x = 14 + i*14
        s.box(x, 18, 9.4, 10, 12, h, 1, BOLD if i == 3 else EDGE)
    rows(s, top, 6, 10, (40,), 6, DETAIL)
    tray_front(s)
