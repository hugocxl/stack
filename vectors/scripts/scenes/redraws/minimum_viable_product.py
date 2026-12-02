from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A bare skateboard, a plain deck on two trucks and four wheels, stands ready as the simplest thing that rolls.'


def draw(s):
    for x in (24, 116):
        for y in (2,):
            f = front(s, x - 14, y, 6)
            f.plate(circ(0, 0, 6), 5)
            f.circle(0, 0, 2.4, DETAIL)
            s.tube([(x - 14, y + 2, 6), (x + 14, y + 2, 6)], 1.4)
            f2 = front(s, x + 14, y, 6)
            f2.plate(circ(0, 0, 6), 5)
    for x in (24, 116):
        block(s, x - 5, 8, 10, 10, 16, 4)
    deck = [(0, 0)]
    f = top(s, 0, 40, 14)
    outline = rounded(0, 0, 140, 32, 16)
    f.raised(outline, 2.4, BOLD)
    g = f.at(0, 0, 2.4)
    for x in (24, 116):
        for dx in (-4, 4):
            for dy in (-5, 5):
                g.circle(x + dx, 16 + dy, .9, DETAIL)
    g.rect(36, 6, 68, 20, 8, GUIDE)
    for x in (24, 116):
        f = front(s, x - 14, 38, 6)
        f.plate(circ(0, 0, 6), 5)
        f.circle(0, 0, 2.4, DETAIL)
        f2 = front(s, x + 14, 38, 6)
        f2.plate(circ(0, 0, 6), 5)
        f2.circle(0, 0, 2.4, DETAIL)
