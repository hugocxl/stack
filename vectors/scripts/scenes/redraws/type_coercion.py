from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arrow2, browser, laptop

DESCRIPTION = "An open laptop shows a quoted token passing through an arrow and coming out as a number-sign token."


def draw(s):
    deck, g = laptop(s, 0, 0, 0, 120, 78, 76)
    w, h = 110, 66
    browser(g, w, h, sidebar=False)
    a = g.key(8, 24, 36, 20, 1.6, 3)
    a.line([(16, 38), (17, 32)], EDGE)
    a.line([(19, 38), (20, 32)], EDGE)
    a.rules(24, 34, [14], 0, DETAIL)
    a.line([(36, 38), (37, 32)], EDGE)
    a.line([(39, 38), (40, 32)], EDGE)
    arrow2(g, [(48, 34), (64, 34)], EDGE, 4)
    b = g.key(68, 24, 34, 20, 2.4, 3, BOLD)
    for d in (0, 5):
        b.line([(79 + d, 28), (81 + d, 40)], BOLD)
    for v in (31, 37):
        b.line([(76, v), (90, v)], BOLD)
    g.rules(8, 14, [60, 40], 5, GUIDE)
