from scenes.redraws._s3 import BOLD, DETAIL, EDGE, oval

DESCRIPTION = "A glockenspiel's bars step down in length from the longest, highlighted bar to the shortest."


def draw(s):
    near = 30
    lengths = [78, 70, 62, 55, 48, 42, 36]
    x0 = -46
    s.box(x0 - 4, near - 6, 0, 7*13 + 6, 5, 7, 1.2)
    s.box(x0 - 4, -2, 0, 7*13 + 6, 5, 7, 1.2)
    for i, length in enumerate(lengths):
        x = x0 + i*13
        ink = BOLD if i == 0 else EDGE
        s.box(x, near - length, 7, 10, length, 3.4, 1.2, ink=ink)
        for y in (near - 3.5, .5):
            s.line([(x + 5 + a, y + b, 10.4) for a, b in oval(0, 0, 1.3, 1.3, count=18)], DETAIL)
