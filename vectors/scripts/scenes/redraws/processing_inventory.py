from geometry import BOLD, DETAIL
from scenes.redraws._s6 import drawer_cabinet, panel

DESCRIPTION = "A filing cabinet's top drawer is pulled out over rows of indexed cards, one record card raised in bold."


def draw(s):
    tray = drawer_cabinet(s, 0, 0, 0, 60, 60, 120, 4, open_=3, pull=50)
    for k in range(7):
        c = panel(s, 7, 66 + k*6, 92, 46, 16 if k % 3 else 19, .6, 1)
        if k % 3 == 0:
            c.raise_(4 + (k//3)*12, 15 if k % 3 else 17, 10, 4, .3, 1)
    c = panel(s, 7, 104, 96, 46, 24, .6, 1, BOLD)
    c.rows(5, 18, (30, 24, 28), 5)
    del tray
