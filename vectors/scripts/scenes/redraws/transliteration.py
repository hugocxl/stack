from geometry import rounded
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arrow2, top

DESCRIPTION = "On a keyboard strip, a Cyrillic Д keycap maps along a printed arrow to its Latin counterpart D keycap."


def cap(s, x, ink):
    s.solid(rounded(x, 0, 44, 44, 5), 6, 14, top=rounded(x + 4, 4, 36, 36, 5), ink=ink)
    return top(s, x + 4, 40, 20)


def draw(s):
    s.box(-8, -6, 0, 160, 56, 6, 4)
    a = cap(s, 0, EDGE)
    a.line([(8, 6), (8, 10), (28, 10), (28, 6)], EDGE)
    a.line([(11, 10), (14, 30), (22, 30), (25, 10)], EDGE)
    b = cap(s, 100, BOLD)
    b.line([(10, 8), (10, 30), (18, 30), (25, 26), (27, 19), (25, 12), (18, 8), (10, 8)], BOLD)
    st = top(s, 0, 50, 6)
    arrow2(st, [(52, 28), (92, 28)], EDGE, 5)
    for x in (52, 64, 76):
        st.rect(x, 6, 8, 8, 1.5, GUIDE)
