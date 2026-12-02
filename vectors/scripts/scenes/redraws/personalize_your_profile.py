from geometry import BOLD, DETAIL
from scenes.redraws._s6 import card, pencil, portrait

DESCRIPTION = "A profile card lies on the desk with a pencil filling in its portrait, drawn in bold."


def draw(s):
    c = card(s, 0, 0, 0, 100, 64, 3, 5)
    c.box(8, 10, 30, 40, 3, DETAIL)
    portrait(c, 23, 30, 26, BOLD)
    c.rows(46, 16, (40, 30, 36), 7)
    c.box(46, 40, 44, 10, 2, DETAIL)
    pencil(s, (68, 96, 4.4), (28, 38, 4.4))
