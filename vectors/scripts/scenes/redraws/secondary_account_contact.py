from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import front, line, plate, rrect

DESCRIPTION = "A pair of wall mailboxes hang side by side, the second, newly added box carrying a bold flag and a plus badge."


def mailbox(s, x, ink=EDGE, flag=False):
    s.box(x, 0, 0, 40, 26, 54, 3, ink)
    f = front(x, 26, 0)
    rrect(s, f, 6, 38, 28, 6, 3, EDGE)
    rrect(s, f, 8, 20, 24, 8, 1.5, DETAIL)
    line(s, f, [(11, 24), (29, 24)], DETAIL)
    s.disk(x + 34, 26, 10, 0, 0, 0)
    if flag:
        s.box(x + 40, 16, 20, 2, 3, 26, .5, BOLD)
        s.box(x + 40, 16, 40, 2, 12, 8, .5, BOLD)


def draw(s):
    mailbox(s, 0)
    mailbox(s, 50, BOLD, flag=True)
    badge(s, "plus", 92, 28, 66, 11)
