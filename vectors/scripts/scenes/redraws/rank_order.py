from geometry import BOLD, DETAIL
from scenes.redraws._s6 import block, front, trophy

DESCRIPTION = "A three-step winners' podium holds a trophy on each step, the tallest cup on the top step in bold."


def draw(s):
    for x, h in ((0, 28), (40, 46), (80, 18)):
        block(s, x, 0, 0, 40, 40, h)
    for i, (x, h) in enumerate(((0, 28), (40, 46), (80, 18))):
        f = front(s, x, 40, 0)
        f.box(12, h*.35, 16, h*.4, 1, DETAIL)
    trophy(s, 20, 20, 28, .8)
    trophy(s, 60, 20, 46, 1.0, BOLD)
    trophy(s, 100, 20, 18, .7)
