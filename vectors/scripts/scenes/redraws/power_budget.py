from geometry import BOLD, EDGE
from scenes.redraws._s6 import block, socket_strip, tube

DESCRIPTION = "A power strip lies with plugs in three of its five sockets, the cord drawing the most power in bold."


def draw(s):
    socket_strip(s, 0, 0, 0, 5)
    tube(s, [(13, 0, 5), (13, -30, 2)], 2, EDGE)
    for i, ink in ((0, EDGE), (2, BOLD), (3, EDGE)):
        y = 14 + i*24
        block(s, 5, y - 7, 10, 16, 14, 12, 3, ink)
        tube(s, [(21, y, 16), (30, y, 16), (36, y, 2), (70, y, 2)], 1.6, ink)
    block(s, 6, 122, 10, 14, 6, 4, 1)
