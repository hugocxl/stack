from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Two bookends stand on an empty wall shelf, holding only the dashed outline of a bookmark between them.'


def draw(s):
    b = block(s, 0, 0, 0, 150, 42, 6)
    b.front.line([(4, 3), (146, 3)], GUIDE)
    for x in (34, 118):
        block(s, x - 22 if x < 60 else x, 6, 6, 22, 30, 2)
        sd = side(s, x, 36, 8)
        sd.plate(rr(30, 50, 2), 2.4)
        sd.rect(4, 4, 22, 42, 1.5, GUIDE)
    d = front(s, 62, 24, 8)
    d.loop([(0, 0), (0, 52), (26, 52), (26, 0), (13, 14)], BOLD, dashed=True)
