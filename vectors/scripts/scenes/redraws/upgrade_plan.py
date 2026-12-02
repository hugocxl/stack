from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, top

DESCRIPTION = "Three plan tiers rise as steps on a base plate, the highest one bold, with an upward-arrow badge beside it."


def draw(s):
    s.box(-8, -8, 0, 136, 56, 6, 4)
    for i, h in enumerate((24, 46, 72)):
        x = i*42
        s.box(x, 0, 6, 36, 40, h, 3, BOLD if i == 2 else EDGE)
        face = front(s, x, 40, 6)
        for k in range(i + 1):
            face.key(8 + k*8, h - 12, 5, 5, .8, 2.5)
        face.rules(6, h - 20, [22, 16], 5)
    badge(s, "up", 140, 30, 64, 12)
