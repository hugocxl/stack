from scenes.redraws._s3 import BOLD, DETAIL, EDGE

DESCRIPTION = "A tray holds five rows of five blocks; in each row a different block stands taller, stepping along the diagonal."


def draw(s):
    n, c, g = 5, 14, 3
    size = n*c + (n + 1)*g
    s.box(0, 0, 0, size, size, 5, 2.5)
    for j in range(n):
        for i in range(n):
            x, y = g + i*(c + g), g + j*(c + g)
            if i == n - 1 - j:
                s.box(x, y, 5, c, c, 22, 1.6, ink=BOLD if i == 2 else EDGE)
                s.line([(x + 3, y + c, 24), (x + c - 3, y + c, 24)], DETAIL)
            else:
                s.box(x, y, 5, c, c, 7, 1.6)
