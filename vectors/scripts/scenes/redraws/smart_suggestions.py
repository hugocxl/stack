from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, laptop

DESCRIPTION = "An open laptop shows an editor where a sparkle-marked completion continues the partly written line, raised as a suggestion chip."


def draw(s):
    deck, g = laptop(s, 0, 0, 0, 120, 78, 76)
    w, h = 110, 66
    browser(g, w, h)
    g.rules(30, 50, [70, 60, 74], 7, DETAIL)
    g.line([(30, 29), (60, 29)], EDGE)
    g.line([(62, 25), (62, 33)], BOLD)
    g.line([(64, 29), (98, 29)], GUIDE, dashed=True)
    chip = g.at(0, 0, 0).raised([(62, 12), (102, 12), (102, 22), (62, 22)], 2, BOLD)
    chip.line([(68, 13.5), (68, 20.5)], BOLD)
    chip.line([(64.5, 17), (71.5, 17)], BOLD)
    chip.line([(76, 17), (96, 17)], DETAIL)
