from geometry import BOLD, DETAIL
from scenes.redraws._s6 import camera, slab

DESCRIPTION = "A camera rests on an editorial brief envelope whose shot list has one item outlined in bold."


def draw(s):
    env = slab(s, 0, 0, 0, 120, 84, 2.4, 2)
    env.line([(0, 0), (60, 30), (120, 0)], DETAIL)
    for j in range(4):
        env.box(10, 50 + j*8, 5, 5, .8, BOLD if j == 1 else DETAIL)
        env.line([(19, 52.5 + j*8), (56, 52.5 + j*8)], BOLD if j == 1 else DETAIL)
    camera(s, 56, 30, 2.4, 54, 24, 34)
