from geometry import DETAIL
from scenes.redraws._s6 import badge, clipboard, hard_hat

DESCRIPTION = "A site hard hat rests on an inspection checklist clipboard, with a clock badge for the booked visit."


def draw(s):
    f = clipboard(s, 0, 0, 0, 70, 92)
    for j in range(4):
        f.box(6, 50 + j*9, 5, 5, 1, DETAIL)
        f.line([(15, 52.5 + j*9), (50, 52.5 + j*9)], DETAIL)
    hard_hat(s, 36, 34, 4, 22)
    badge(s, "clock", 92, 92, 18, 12)
