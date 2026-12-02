from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, magnifier, sheet

DESCRIPTION = "A test sheet shows one crate beside a group of three, with a magnifier laid over the group."


def draw(s):
    f = sheet(s, 0, 0, 0, 110, 80, 1)
    f.rows(8, 70, (40, 30), 6)
    f.line([(55, 8), (55, 52)], DETAIL, dashed=True)
    block(s, 18, 22, 1, 16, 16, 12)
    for (x, y) in ((66, 16), (84, 16), (75, 34)):
        block(s, x, y, 1, 14, 14, 10, 0, EDGE)
    m = magnifier(s, 82, 30, 14, 22, 26, (1, 1))
    m.oval(0, 0, 20, 20, BOLD)
