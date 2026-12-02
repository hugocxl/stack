from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, rrect

DESCRIPTION = "Three chairs face a round pedestal table from three sides, one of them pulled out as an open seat."


def chair(s, x, y, facing, ink=EDGE):
    """A four-legged chair centred on (x, y) whose seat faces along `facing` (+x, -x, +y)."""
    for dx in (-7, 7):
        for dy in (-7, 7):
            s.tube([(x + dx, y + dy, 0), (x + dx, y + dy, 17)], 1.2, DETAIL)
    fx, fy = facing
    if fx:   # backrest on the side away from the table
        bx = x - fx*9.5 - 1.5
        s.box(bx, y - 10, 21, 3, 20, 19, 1.2, ink)
    else:
        by = y - fy*9.5 - 1.5
        s.box(x - 10, by, 21, 20, 3, 19, 1.2, ink)
    s.box(x - 10, y - 10, 17, 20, 20, 4, 3, ink)


def draw(s):
    chair(s, 0, -44, (0, 1))
    chair(s, -46, 0, (1, 0))
    s.disk(0, 0, 0, 15, 15, 3)
    s.disk(0, 0, 3, 3.5, 3.5, 27, DETAIL)
    s.disk(0, 0, 30, 34, 34, 4)
    top = ground(0, 0, 34)
    s.ellipse(0, 0, 34, 27, 27, DETAIL)
    for x in (-8, 8):
        rrect(s, top, x - 5, -4, 10, 8, 1.5, DETAIL)
    chair(s, 60, 0, (-1, 0), BOLD)
