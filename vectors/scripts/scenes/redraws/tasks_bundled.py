from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, profile, rod, top

DESCRIPTION = "A spring binder clip grips the stepped top edges of three stacked task cards lying on the desk."


def draw(s):
    for k in range(3):
        c = top(s, k*8, 80 - k*8, k*2.4)
        c.plate(rounded(0, 0, 96, 70, 4), 2.4)
        c.rect(8, 48, 14, 14, 2.5, EDGE)
        c.rules(28, 58, [44, 30], 7, DETAIL)
        c.rules(8, 30, [72, 56], 7, GUIDE)
    clip = top(s, 40, 72, 7.2)
    clip.plate([(0, 0), (40, 0), (40, 26), (0, 26)], 5, BOLD)
    clip.line([(4, 13), (36, 13)], DETAIL)
    for x in (44, 76):
        rod(s, (x, 46, 12.2), (x, 46, 30), 1.2)
    rod(s, (43, 46, 30), (77, 46, 30), 1.4)
