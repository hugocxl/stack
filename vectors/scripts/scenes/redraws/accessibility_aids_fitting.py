from scenes.redraws._s0 import BOLD, DETAIL, GUIDE, draw_on, wheelchair, xy

DESCRIPTION = "A custom-moulded seat cushion hovers above the sling seat of a manual wheelchair, ready to be fitted."


def draw(s):
    wheelchair(s)
    s.box(19, 2, 50, 34, 30, 6, 6, BOLD)
    top = xy(19, 2, 56)
    for k in range(3):
        draw_on(s, top, [(6, 8 + 7*k), (28, 8 + 7*k)], DETAIL)
    for x in (24, 46):
        s.line([(x, 17, 34), (x, 17, 48)], GUIDE, dashed=True)
