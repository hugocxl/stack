from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, studio_mic

DESCRIPTION = "A broadcast microphone in its shock mount stands beside a row of three recorded episode cassettes, one in bold."


def draw(s):
    for i in range(3):
        b = block(s, 40, -10 + i*14, 0, 44, 12, 28, 1, BOLD if i == 2 else EDGE)
        f = front(s, 40, 2 + i*14, 0)
        f.box(6, 8, 32, 12, 2, DETAIL)
        f.oval(15, 14, 3, 3, DETAIL)
        f.oval(29, 14, 3, 3, DETAIL)
        del b
    studio_mic(s, 0, 40, 0)
