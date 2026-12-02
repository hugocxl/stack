from geometry import BOLD, DETAIL
from scenes.redraws._s6 import block, turned

DESCRIPTION = "A database drum feeds a funnel that filters rows down onto a sorting tray, the chosen path in bold."


def draw(s):
    tray = block(s, -10, -10, 0, 70, 60, 6, 2)
    for i in range(4):
        tray.box(6 + i*15, 8, 12, 44, 1, BOLD if i == 1 else DETAIL)
    for k in range(4):
        block(s, 12, 8 + k*10, 6, 10, 8, 4 + k*2, 1, BOLD)
    s.tube([(25, 25, 12), (25, 25, 40)], 2, BOLD)
    turned(s, [(2.4, 40), (3, 48), (20, 66), (21, 68)], 25, 25, 0)
    s.line([(25 + 17*__import__("math").cos(a/57.3), 25 + 17*__import__("math").sin(a/57.3), 68) for a in range(0, 361, 10)], DETAIL)
    for k in range(3):
        s.disk(25, 25, 80 + k*14, 22, 22, 11)
