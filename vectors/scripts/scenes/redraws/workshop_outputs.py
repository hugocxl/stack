from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, lean, rod

DESCRIPTION = "A flip-chart easel on three legs holds a decision sheet of sticky notes, the selected outcome note raised and checked."


def draw(s):
    rod(s, (50, -40, 0), (50, -6, 112), 2)
    for x in (6, 94):
        rod(s, (x, 4, 0), (x, -14, 122), 2.2)
    board = lean(s, 0, 4, 40, 10)
    board.plate([(0, 0), (100, 0), (100, 84), (0, 84)], 3)
    board.key(-4, -4, 108, 4, 3, 1)
    paper = board.at(0, 0, 0)
    paper.raised([(4, 4), (96, 4), (96, 84), (4, 84)], .6)
    p = board.at(0, 0, .6)
    p.rect(10, 70, 44, 6, 1.5, DETAIL)
    for i, (x, v) in enumerate(((10, 40), (36, 40), (62, 40), (10, 12), (36, 12), (62, 12))):
        if i == 4:
            n = p.key(x, v, 22, 22, 3, 1.5, BOLD)
            n.glyph("check", x + 11, v + 11, 6, BOLD)
        else:
            p.rect(x, v, 22, 22, 1.5, EDGE)
            p.rules(x + 4, v + 16, [14, 10], 4, GUIDE)
