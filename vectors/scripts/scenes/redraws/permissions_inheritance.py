from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import key

DESCRIPTION = "A master key in bold and two smaller keys cut from it hang together on one split key ring."


def draw(s):
    s.ring(0, 0, 0, 22, 22, 3, 2.4)
    key(s, 10, 30, 0, 78, 14, 2.8, BOLD, (1, 1, 0, 1, 1))
    key(s, 20, 4, 3, 62, 11, 2.4, EDGE, (1, 0, 1, 1))
    key(s, 6, -22, 5.6, 50, 10, 2.2, EDGE, (0, 1, 1))
