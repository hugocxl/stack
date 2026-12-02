from geometry import BOLD
from scenes.redraws._s6 import binder, block

DESCRIPTION = "Three policy binders stand on a shelf, the newest pulled halfway out in bold for staged roll-out."


def draw(s):
    block(s, -8, -6, -6, 92, 96, 6, 1)
    binder(s, 0, 0, 0, 56, 80, 20, (0,))
    binder(s, 0, 24, 0, 56, 80, 20, (1,))
    c = binder(s, 22, 48, 0, 56, 80, 20, (2,), bold_tab=2)
    c.box(10, 46, 36, 18, 1.5, BOLD)
    c.rows(14, 58, (26, 18), 5)
