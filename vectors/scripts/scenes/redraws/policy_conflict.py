
from scenes.redraws._s6 import binder, warning

DESCRIPTION = "Two policy binders stand side by side with clashing bold index tabs and a warning triangle in front of them."


def draw(s):
    binder(s, 0, 0, 0, tabs=(0, 2), bold_tab=2)
    c = binder(s, 0, 24, 0, tabs=(1, 2), bold_tab=2)
    c.box(10, 46, 36, 18, 1.5)
    c.rows(14, 58, (26, 18), 5)
    warning(s, 82, 84, 0, 34, 4)
