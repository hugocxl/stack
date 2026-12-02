from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, picture, side, tilted

DESCRIPTION = "A street newspaper vending box shows the day's front page behind its window, the coin slot in bold."


def draw(s):
    for x, y in ((4, 4), (50, 4), (4, 42), (50, 42)):
        block(s, x, y, 0, 4, 4, 24)
    block(s, 0, 0, 24, 58, 50, 50, 2)
    lid = tilted(s, 0, 50, 74, 58, 18, 60, 3, 2)
    del lid
    f = front(s, 0, 50, 24)
    f.box(4, 6, 40, 38, 2, EDGE)
    pg = f.at(8, 10, .1)
    picture(pg, 2, 6, 18, 14)
    pg.rows(2, 28, (28, 24), 4)
    pg.rows(24, 18, (8, 8, 6), 4)
    f.box(46, 30, 8, 14, 1.5, BOLD)
    f.line([(50, 34), (50, 40)], BOLD)
    f.box(46, 10, 8, 6, 1, DETAIL)
    side(s, 58, 50, 24).box(6, 6, 38, 38, 2, DETAIL)
