from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, smartphone

DESCRIPTION = "A smartphone in a desk stand lists three search results with thumbnails above a bold open downward chevron for more."


def draw(s):
    g = smartphone(s, 0, 0, 0, 54, 104)
    g.rect(4, 86, 40, 6, 3, DETAIL)
    for i in range(3):
        v = 66 - i*18
        g.rect(4, v - 6, 12, 12, 2, EDGE)
        g.rules(20, v + 3, [22, 16], 5, DETAIL)
    g.line([(16, 12), (24, 5), (32, 12)], BOLD)
    g.line([(16, 18), (24, 11), (32, 18)], DETAIL)
