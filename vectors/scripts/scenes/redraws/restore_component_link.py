from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line, rrect
from scenes.redraws._s7 import chain_pair

DESCRIPTION = "A thick component tile with a raised four-diamond emblem has a pair of interlocked chain links fastened to its upper corner."


def draw(s):
    s.box(0, 0, 0, 90, 80, 12, 8)
    top = ground(0, 80, 12)
    rrect(s, top, 6, 6, 78, 68, 5, DETAIL)
    for x, y in ((38, 22), (52, 36), (38, 50), (24, 36)):
        s.box(x - 6, y - 6, 12, 12, 12, 4, 2, EDGE)
    s.box(78, 2, 12, 10, 10, 4, 2)
    chain_pair(s, 82, 8, 36, 24)
