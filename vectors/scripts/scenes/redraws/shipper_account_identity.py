from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, lanyard_badge

DESCRIPTION = "A carrier ID badge hangs from a lanyard clip, a cargo van drawn in its portrait frame above account lines."


def draw(s):
    c = lanyard_badge(s, 0, 0, 0, 70, 96)
    c.rect(10, 42, 50, 34, 2, EDGE)
    c.loop([(16, 52), (16, 66), (40, 66), (44, 60), (52, 58), (54, 52)], BOLD)
    c.circle(24, 51, 3.4, BOLD)
    c.circle(46, 51, 3.4, BOLD)
    c.rect(18, 59, 12, 5, 1, DETAIL)
    c.rules(10, 30, [44, 34], 7)
    c.rect(10, 8, 30, 7, 1.5, DETAIL)
