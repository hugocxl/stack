from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An open orientation booklet shows three member portraits on one page and a three-step checklist on the facing page.'


def draw(s):
    l, r = open_book(s, 0, 0, 0, 62, 84)
    for i in range(3):
        l.rect(6 + i*18, 52, 15, 19, 2, DETAIL)
        avatar(l, 13.5 + i*18, 57, 11, EDGE)
    l.rules(6, 40, [48, 36, 42, 28], 7)
    for i in range(3):
        checkbox(r, 8, 64 - i*20, 8, i == 0, EDGE if i else BOLD)
        r.rules(21, 70 - i*20, [34, 24], 5)
