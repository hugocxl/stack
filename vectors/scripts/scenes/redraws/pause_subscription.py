from geometry import DETAIL, EDGE
from scenes.redraws._s6 import badge, block, front, hcyl, slab, spanel

DESCRIPTION = "A curbside mailbox on its post holds a delivered magazine, its flag lowered, beside a pause badge."


def draw(s):
    block(s, 18, 30, 0, 8, 8, 44)
    block(s, 6, 14, 44, 32, 46, 3)
    body = block(s, 8, 16, 47, 28, 42, 12, 0)
    hcyl(s, 22, 16, 59, 14, 42, "y")
    door = front(s, 8, 58, 47)
    door.line([(0, 12), (28, 12)], DETAIL)
    door.line([(12, 17), (16, 17)], EDGE)
    mag = slab(s, 11, 52, 49, 22, 18, 1.4)
    mag.line([(3, 12), (15, 12)], DETAIL)
    spanel(s, 36.5, 40, 52, 22, 4, 1.4)
    del body
    badge(s, "pause", 68, 60, 32, 13)
