from geometry import BOLD, DETAIL
from scenes.redraws._s6 import block, desk, panel

DESCRIPTION = "A dressing-room vanity mirror ringed with bulbs sits over a dressing table, the bulb ring in bold."


def draw(s):
    panel(s, -20, 0, 0, 160, 130, 3)
    m = panel(s, 14, 6, 66, 92, 60, 4, 2)
    m.box(8, 8, 76, 44, 1, DETAIL)
    m.line([(20, 40), (36, 24)], DETAIL)
    m.line([(28, 46), (48, 26)], DETAIL)
    for i in range(6):
        m.oval(8 + i*15.2, 56, 3, 3, BOLD)
        m.oval(8 + i*15.2, 4, 3, 3, BOLD)
    for j in range(1, 4):
        m.oval(4, 4 + j*13, 3, 3, BOLD)
        m.oval(88, 4 + j*13, 3, 3, BOLD)
    desk(s, 4, 4, 0, 112, 44, 56)
    block(s, 20, 20, 56, 14, 10, 12, 2)
