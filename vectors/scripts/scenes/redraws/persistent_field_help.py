from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import panel, question

DESCRIPTION = "A form panel's middle input carries a raised help tab with a question mark that stays beside it."


def draw(s):
    f = panel(s, 0, 0, 0, 96, 76, 4, 4)
    for j, v in enumerate((50, 30, 10)):
        f.rows(8, v + 16, (22,), 5)
        if j == 1:
            box = f.raise_(8, v, 60, 11, 1.4, 2, BOLD)
            box.line([(4, 5.5), (26, 5.5)], DETAIL)
        else:
            f.box(8, v, 60, 11, 2, DETAIL)
    tab = f.raise_(72, 28, 18, 16, 3, 3, EDGE)
    question(tab, 9, 8, 9, BOLD)
    f.line([(68, 35.5), (72, 35.5)], EDGE)
