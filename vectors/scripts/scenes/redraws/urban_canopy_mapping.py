from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, rod, top, turned

DESCRIPTION = "Three street trees line a city block model, each with its canopy footprint mapped as a dashed ring on the pavement."


def draw(s):
    block = top(s, 0, 110, 0)
    block.plate([(0, 0), (150, 0), (150, 110), (0, 110)], 6)
    block.line([(0, 34), (150, 34)], DETAIL)
    block.line([(0, 20), (150, 20)], GUIDE)
    for x, w, d, h in ((90, 50, 36, 34), (12, 58, 36, 22), (8, 34, 28, 46)):
        pass
    s.box(10, 10, 0, 44, 40, 30, 1.5)
    s.box(60, 10, 0, 34, 40, 46, 1.5)
    s.box(100, 10, 0, 42, 40, 22, 1.5)
    for i, x in enumerate((28, 75, 122)):
        y = 82
        ring = top(s, 0, 0, 0)
        s.ellipse(x, y, 0, 20, 20, BOLD if i == 1 else DETAIL)
        rod(s, (x, y, 0), (x, y, 20), 2.2)
        turned(s, [(.01, 14), (10, 16), (15, 24), (15, 32), (11, 40), (.01, 44)], x, y, 6,
               BOLD if i == 1 else EDGE)
