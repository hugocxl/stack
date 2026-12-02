from geometry import BOLD, DETAIL
from scenes.redraws._s6 import book, panel

DESCRIPTION = "A closed hardback lies with a bold ribbon bookmark hanging from its pages about two thirds through."


def draw(s):
    c = book(s, 0, 0, 0, 70, 96, 18, 2)
    c.box(14, 58, 42, 20, 2, DETAIL)
    c.rows(20, 24, (30,), 5)
    panel(s, 46, 94.5, -6, 6, 22, .5, 0, BOLD)
