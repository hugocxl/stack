from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, turned, xy

DESCRIPTION = "A stack of change sheets in a letter tray is stamped in one stroke, the approval mark bold on the top sheet and a check badge at the tray's lip."


def draw(s):
    s.box(0, 0, 0, 84, 104, 4, 3)
    s.box(0, 0, 4, 3, 104, 10, 1)
    s.box(0, 0, 4, 84, 3, 10, 1)
    for k in range(7):
        s.box(8 + k*.8, 8 - k*.4, 4 + k*1.6, 68, 88, 1.6, 1)
    top = xy(13.6, 5.2, 4 + 7*1.6)
    for k in range(6):
        draw_on(s, top, [(8, 76 - 8*k), (8 + (44 if k % 2 else 30), 76 - 8*k)], DETAIL)
    draw_on(s, top, loop(rounded(30, 14, 26, 14, 3)), BOLD)
    draw_on(s, top, [(36, 21), (41, 17), (50, 25)], BOLD)
    s.box(81, 0, 4, 3, 104, 10, 1)
    s.box(0, 101, 4, 84, 3, 10, 1)
    s.box(50, 56, 34, 22, 22, 6, 2)
    turned(s, [(4, 40), (4, 48), (8, 52), (8, 57), (5, 59)], 61, 67, 0, steps=3)
    badge(s, "check", 70, 110, 20, 9)
