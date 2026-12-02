from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import flag_pole

DESCRIPTION = "Stepping stones wind across a ground plate from an entry arch past a midpoint marker to a flag."


def draw(s):
    s.box(-6, -6, 0, 132, 84, 4, 4)
    # Entry arch on the x-z plane at the start.
    for x in (2, 20):
        s.box(x, 58, 4, 4, 4, 26, 1)
    s.box(0, 58, 30, 26, 4, 4, 1)
    stones = [(9, 46), (9, 34), (21, 34), (33, 34), (45, 34), (45, 22), (57, 22), (69, 22),
              (81, 22), (81, 34), (81, 46), (93, 46), (105, 46)]
    for i, (x, y) in enumerate(stones):
        s.box(x - 1, y - 1, 4, 11, 11, 2, 2.5, DETAIL)
    s.disk(61.5, 26.5, 6, 2, 2, 10)
    s.disk(61.5, 26.5, 16, 4, 4, 2)
    flag_pole(s, 110, 50, 6, 36, 16)
