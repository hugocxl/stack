from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import ground, line, rrect

DESCRIPTION = "A key-ring code token shows two rows of grouped code marks on its display above a press button, an open-padlock badge beside it."


def draw(s):
    s.ring(-24, 44, 0, 16, 16, 2.4, 3)
    s.box(-10, 34, 0, 10, 20, 8, 3, DETAIL)
    s.box(0, 18, 0, 96, 52, 14, 10)
    top = ground(0, 70, 14)
    rrect(s, top, 12, 22, 62, 24, 3, EDGE)
    for row, v in enumerate((38, 29)):
        for g in range(3):
            for k in range(3):
                u = 18 + g*18 + k*4.5
                line(s, top, [(u, v), (u + 2.5, v)], BOLD if row == 0 else EDGE)
    s.disk(84, 44, 14, 6, 6, 2, EDGE)
    badge(s, "unlock", 100, 30, 34, 12)
