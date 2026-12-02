from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A member's lanyard badge drops through the slot of a returns box, its strap trailing above the lid."


def draw(s):
    b = block(s, 0, 0, 0, 80, 60, 70)
    b.front.rect(6, 6, 68, 42, 2, DETAIL)
    b.front.rect(28, 54, 24, 8, 1.5, EDGE)
    b.front.line([(32, 58), (48, 58)], BOLD)
    b.top.rect(14, 26, 52, 6, 1.5, EDGE)
    c = front(s, 24, 32, 62)
    c.plate(rr(32, 40, 3), 1.4, BOLD)
    c.rect(8, 16, 16, 16, 2, DETAIL)
    avatar(c, 16, 19, 12, EDGE)
    c.rect(12, 35, 8, 2.4, 1, DETAIL)
    c.line([(6, 10), (26, 10)], DETAIL)
    s.tube([(36, 32, 101), (30, 30, 122), (40, 28, 132), (50, 30, 122), (44, 32, 101)], 1.2)
