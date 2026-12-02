from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A hand truck carries an account box labelled with a portrait, tipped back on its two wheels and ready to move.'


def draw(s):
    wheel(s, -4, 10, 0, 12, 4)
    for x in (2, 46):
        s.tube([(x, 6, 8), (x, 6, 104), (x, 14, 116)], 2.4)
    block(s, 0, 6, 2, 48, 30, 3)
    b = block(s, 4, 9, 5, 40, 26, 34)
    b.top.line([(20, 0), (20, 26)], DETAIL)
    c = block(s, 4, 9, 39, 40, 26, 40, BOLD)
    c.top.line([(20, 0), (20, 26)], DETAIL)
    lab = c.front.at(7, 9)
    lab.rect(0, 0, 26, 22, 2, EDGE)
    avatar(lab, 9, 5, 13, EDGE)
    lab.rules(16, 15, [7, 5], 4)
    s.tube([(2, 14, 116), (46, 14, 116)], 2.6)
    wheel(s, 52, 10, 0, 12, 4)
