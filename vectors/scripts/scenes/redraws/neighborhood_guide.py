from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An open neighbourhood guide shows a street map with one marked spot on its left page and three short place entries on the right.'


def draw(s):
    l, r = open_book(s, 0, 0, 0, 62, 84)
    l.line([(0, 30), (62, 40)], DETAIL)
    l.line([(0, 34), (62, 44)], DETAIL)
    l.line([(22, 0), (30, 84)], DETAIL)
    l.line([(26, 0), (34, 84)], DETAIL)
    l.line([(0, 64), (28, 62)], GUIDE)
    l.line([(36, 18), (62, 14)], GUIDE)
    l.rect(6, 6, 12, 18, 1, GUIDE)
    l.rect(40, 52, 16, 22, 1, GUIDE)
    l.circle(46, 30, 4, BOLD)
    l.circle(46, 30, 1.2, BOLD)
    for i in range(3):
        r.rect(8, 60 - i*22, 14, 14, 2, DETAIL)
        r.rules(26, 72 - i*22, [28, 20], 6)
