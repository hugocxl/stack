from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A member profile form on a standing clipboard has one empty field outlined in dashes beside the portrait.'


def draw(s):
    pf, (w, h) = clipboard(s, lean(s, 0, 0, 0, 12), 84, 108)
    pf.rect(6, h - 30, 22, 22, 2, DETAIL)
    avatar(pf, 17, h - 24, 16, DETAIL)
    pf.rules(33, h - 13, [28, 20], 6)
    for i, y in enumerate((h - 46, h - 62, h - 78)):
        pf.line([(6, y + 9), (22, y + 9)], GUIDE)
        if i == 1:
            pf.rect(6, y, w - 12, 7, 1.5, BOLD, dashed=True)
        else:
            pf.rect(6, y, w - 12, 7, 1.5, DETAIL)
            pf.line([(9, y + 3.5), (9 + (30 if i else 40), y + 3.5)], DETAIL)
