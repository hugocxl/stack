from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import desk_pad, line, rows

DESCRIPTION = "Four faded lines sit struck out above a short retained paragraph on a spiral desk pad, beside a minus badge."


def draw(s):
    page = desk_pad(s)
    for i, w in enumerate((64, 58, 66, 44)):
        v = 76 - i*8
        line(s, page, [(10, v), (10 + w, v)], GUIDE, dashed=True)
    rows(s, page, 10, 36, (60, 38), 8, EDGE)
    line(s, page, [(6, 40), (6, 26)], BOLD)
    p = page.at(84, 50, 2)
    badge(s, "minus", p[0], p[1], p[2], 12)
