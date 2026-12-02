from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Two rows of commit pegs run along grooves on a board and curve together into one larger, outlined merge peg.'


def draw(s):
    b = slab(s, 0, 0, 0, 160, 70, 6, 8)
    t = b.top
    t.line([(12, 50), (110, 50)], DETAIL)
    t.line([(12, 20), (60, 20), (80, 22), (96, 34), (110, 47)], DETAIL)
    t.line([(116, 50), (150, 50)], DETAIL)
    for x in (20, 44, 68, 92):
        cyl(s, x, 70 - 50, 6, 4.6, 5, EDGE, 2.4)
    for x in (20, 44):
        cyl(s, x, 70 - 20, 6, 4.6, 5, EDGE, 2.4)
    cyl(s, 74, 70 - 22, 6, 4.6, 5, EDGE, 2.4)
    cyl(s, 92, 70 - 32, 6, 4.6, 5, EDGE, 2.4)
    cyl(s, 140, 70 - 50, 6, 4.6, 5, EDGE, 2.4)
    cyl(s, 114, 70 - 50, 6, 8, 8, BOLD, 4.4)
