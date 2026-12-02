from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An open welcome box holds a membership card with a ribbon rosette and a folded booklet.'


def draw(s):
    from scenes.redraws._sf import open_carton
    close = open_carton(s, 0, 0, 0, 92, 60, 40, .5)
    bk = front(s, 10, 22, 4)
    bk.plate(rr(36, 52, 1.5), 3)
    bk.rules(6, 44, [24, 18, 22], 6)
    bk.rect(6, 8, 24, 18, 1.5, DETAIL)
    c = front(s, 36, 34, 6)
    c.plate(rr(52, 50, 4), 1.4, BOLD)
    c.rules(6, 42, [22, 14], 6)
    c.circle(36, 24, 8, EDGE)
    star(c, 36, 24, 5, BOLD)
    c.line([(32, 17), (28, 4), (32, 7), (34, 3)], EDGE)
    c.line([(40, 17), (44, 4), (40, 7), (38, 3)], EDGE)
    close()
