from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A standing clipboard checklist shows two ticked rows and a third row still outlined in dashes.'


def draw(s):
    pf, (w, h) = clipboard(s, lean(s, 0, 0, 0, 12), 84, 108)
    pf.rules(6, h - 10, [40, 28], 6)
    for i in range(3):
        y = h - 40 - i*20
        if i < 2:
            checkbox(pf, 6, y, 9, True, EDGE, BOLD)
            pf.rules(20, y + 6, [44, 30], 4.5)
        else:
            pf.rect(4, y - 3, w - 8, 15, 2, BOLD, dashed=True)
            pf.rect(6, y, 9, 9, 1.5, DETAIL)
