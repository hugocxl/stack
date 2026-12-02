from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, keycaps, leaning, loop, rounded, slab, smooth, tube, xy

DESCRIPTION = "A desk telephone with its handset in the cradle and a twelve-key pad confirms an appointment with a check badge."


def draw(s):
    s.box(0, 0, 0, 90, 78, 14, 8)
    keycaps(s, 44, 36, 14, 3, 4, 7, 2.4, 2.4, pressed=(1, 3))
    draw_on(s, xy(0, 0, 14), loop(rounded(8, 38, 30, 14, 2)), DETAIL)
    draw_on(s, xy(0, 0, 14), [(12, 45), (30, 45)], DETAIL)
    for y in (6, 28):
        s.box(8, y, 14, 74, 6, 6, 2)
    handle = smooth([(14, 17, 26), (30, 17, 30), (60, 17, 30), (76, 17, 26)], 4)
    s.box(6, 7, 20, 20, 22, 8, 6)
    s.box(64, 7, 20, 20, 22, 8, 6)
    tube(s, handle, 5)
    badge(s, "check", 98, 30, 34, 10)
