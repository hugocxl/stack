from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A three-step partner podium rises from a broad bronze step to the top tier, which carries a star plaque.'


def draw(s):
    for i, (x, h) in enumerate(((0, 30), (44, 60), (88, 44))):
        b = block(s, x, 0, 0, 44, 50, h, BOLD if i == 1 else EDGE)
        b.front.rect(6, 6, 32, h - 12, 2, DETAIL)
        b.front.line([(12, h - 18), (32, h - 18)], GUIDE)
        b.top.rect(4, 4, 36, 42, 2, GUIDE)
    star(pl.at(10, 10), 0, 0, 6, BOLD) if False else None
    for k in range(2):
        pass
    pz = front(s, 66, 50.1, 30)
    star(pz, 0, 6, 9, BOLD)
