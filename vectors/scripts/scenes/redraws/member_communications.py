from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An association newsletter with a masthead and a picture stands out of the slot of a wall-mounted member mailbox.'


def draw(s):
    b = block(s, 0, 0, 0, 74, 34, 86)
    f = b.front
    f.rect(5, 5, 64, 58, 2, EDGE)
    f.rect(27, 52, 20, 5, 1.5, DETAIL)
    f.circle(37, 30, 2.2, DETAIL)
    f.line([(37, 30), (37, 26)], DETAIL)
    f.rect(5, 68, 64, 12, 2, DETAIL)
    b.side.rect(6, 10, 22, 66, 1.5, GUIDE)
    b.top.rect(8, 15, 58, 4, 1.2, DETAIL)
    n = front(s, 12, 17, 86)
    n.plate(rr(48, 52, 1.2), 1.2, BOLD)
    n.rect(4, 40, 40, 8, 1, EDGE)
    n.rect(4, 18, 22, 18, 1, DETAIL)
    n.line([(5, 21), (12, 30), (17, 25), (21, 29), (25, 21)], DETAIL)
    n.rules(29, 34, [15, 13, 15, 10], 4.5)
    n.line([(24, 2), (24, 15)], GUIDE)
