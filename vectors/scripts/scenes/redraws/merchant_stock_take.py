from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A two-shelf stock rack holds cartons, and the front carton carries a tally label being counted.'


def draw(s):
    for x in (0, 110):
        for y in (0, 40):
            post(s, x, y, 0, 96, 1.8) if y == 0 else None
    for z in (6, 50):
        block(s, 0, 0, z, 112, 42, 3)
    for x, w, h in ((6, 30, 26), (40, 26, 34), (70, 34, 30)):
        b = block(s, x, 4, 53, w, 34, h)
        b.top.line([(w/2, 0), (w/2, 34)], DETAIL)
    for x, w, h in ((6, 34, 30), (44, 28, 24)):
        b = block(s, x, 4, 9, w, 34, h)
        b.top.line([(w/2, 0), (w/2, 34)], DETAIL)
    b = block(s, 76, 14, 9, 32, 34, 32, BOLD)
    b.top.line([(16, 0), (16, 34)], DETAIL)
    lab = b.front.at(5, 8)
    lab.rect(0, 0, 22, 15, 1.5, EDGE)
    for i in range(4):
        lab.line([(4 + i*3, 3), (4 + i*3, 12)], BOLD)
    lab.line([(2.5, 4), (15, 11)], BOLD)
    for x in (0, 110):
        post(s, x, 42, 0, 96, 1.8)
