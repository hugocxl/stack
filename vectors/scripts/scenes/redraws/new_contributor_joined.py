from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Three lanyard ID cards hang from a row of wall hooks, the newest one swinging in front with a check badge.'


def draw(s):
    w = block(s, 0, 0, 0, 150, 6, 100)
    rail = block(s, 6, 6, 82, 138, 5, 6)
    for i, x in enumerate((26, 66, 106)):
        new = i == 2
        s.tube([(x, 9, 84), (x, 13, 86), (x, 15, 82)], 1.2)
        dy = 18 if new else 10
        s.line([(x, 14, 82), (x - 10, dy, 58)], DETAIL)
        s.line([(x, 14, 82), (x + 10, dy, 58)], DETAIL)
        c = front(s, x - 15, dy, 22)
        c.plate(rr(30, 38, 3), 1.4, BOLD if new else EDGE)
        c.rect(11, 32, 8, 3, 1, DETAIL)
        c.rect(7, 12, 16, 16, 2, DETAIL)
        avatar(c, 15, 15, 12, EDGE)
        c.rules(7, 7, [16], 4)
    badge(s, "check", 124, 22, 58, 9)
