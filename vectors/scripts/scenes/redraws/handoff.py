from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, oval, rrect, seg

DESCRIPTION = "A document folder rides a short roller conveyor from one workstation counter to the next."


def station(s, x, y):
    s.box(x, y, 0, 40, 40, 40, 1.5)
    s.box(x - 2, y - 2, 40, 44, 44, 3, 1)
    f = fy(x, y + 40, 0)
    rrect(s, f, 4, 4, 32, 30, 1.5, DETAIL)
    rrect(s, f, 15, 28, 10, 3, 1, DETAIL)


def draw(s):
    station(s, 0, 0)
    # The conveyor bridges between the stations at counter height.
    s.box(40, 8, 34, 60, 3, 9, .6)
    for k in range(10):
        x = 44 + k*6
        s.tube([(x, 11, 41), (x, 31, 41)], 2.2, DETAIL)
    s.box(40, 31, 34, 60, 3, 9, .6)
    for x in (46, 94):
        s.box(x, 30, 0, 3, 3, 34, .5)
    # The folder on the rollers.
    s.box(56, 12, 43.2, 30, 18, 3, 1, ink=BOLD)
    s.box(62, 12, 46.2, 8, 2, 2, .4, ink=BOLD)
    station(s, 100, 0)
    for x, y in ((8, 8), (108, 8)):
        s.box(x, y, 43, 20, 14, 2, .8)
