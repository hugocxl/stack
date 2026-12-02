from geometry import BOLD, DETAIL
from scenes.redraws._s6 import block, wedge

DESCRIPTION = "A station ticket validator post has a season pass resting on its reader, the reader's ring lit in bold."


def draw(s):
    block(s, -6, -6, 0, 52, 46, 4, 2)
    block(s, 4, 4, 4, 32, 26, 92, 3)
    top = wedge(s, 0, 0, 96, 40, 34, 8, 22)
    top.box(4, 4, 32, 22, 3, DETAIL)
    top.oval(20, 15, 9, 7, BOLD)
    c = top.raise_(6, 6, 28, 18, .8, 2)
    c.box(3, 10, 6, 5, 1, DETAIL)
    c.rows(12, 13, (12, 10), 4)
