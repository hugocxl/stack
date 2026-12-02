from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, socket_strip, tube

DESCRIPTION = "A power strip lies with plugs in three of its five sockets and their cords laid out side by side, the heaviest load in bold."


def draw(s):
    tube(s, [(13, 0, 5), (13, -16, 5), (13, -22, 1.6), (13, -50, 1.6)], 2, EDGE)
    f = socket_strip(s, 0, 0, 0, 5)
    f.raise_(5, 124, 16, 8, 1.6, 2)
    for i, ink in ((0, EDGE), (2, BOLD), (3, EDGE)):
        y = 14 + i*24
        tube(s, [(21, y, 17), (36, y, 17), (44, y, 14), (48, y, 6), (52, y, 1.6), (92, y, 1.6)], 1.6, ink)
        b = block(s, 5, y - 7, 10, 16, 14, 13, 3, ink)
        b.line([(4, 7), (12, 7)], DETAIL)
