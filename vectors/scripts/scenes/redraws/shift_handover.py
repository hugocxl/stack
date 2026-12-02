from scenes.redraws._kit import arrow
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, profile

DESCRIPTION = "A wall staff roster board shows two rows of shift blocks, and a bold transfer arrow bridges the adjacent blocks where one shift hands over to the next."


def draw(s):
    b = front(s, 0, 0, 0)
    b.plate([(0, 0), (170, 0), (170, 96), (0, 96)], 6)
    b.line([(0, 82), (170, 82)], DETAIL)
    for i in range(7):
        b.line([(30 + i*20, 84), (30 + i*20, 94)], GUIDE)
    for r, (v, blocks) in enumerate(((50, ((30, 70),)), (16, ((100, 60),)))):
        profile(b, 15, v + 12, 9, EDGE)
        for x, w in blocks:
            blk = b.at(0, 0, 0).raised([(x, v), (x + w, v), (x + w, v + 24), (x, v + 24)], 3, BOLD if r else EDGE)
            blk.rules(x + 6, v + 16, [w - 24, w - 36], 6)
    k = b.at(0, 0, 3)
    k.line([(90, 62), (106, 62), (106, 44)], BOLD)
    k.line([(102, 48), (106, 44), (110, 48)], BOLD)
