from scenes.redraws._s3 import BOLD, DETAIL, EDGE, keycap

DESCRIPTION = "A mechanical keyboard with full rows of keycaps has its tall return key pressed down."


def draw(s):
    W, D = 170, 60
    s.box(0, 0, 0, W, D, 7, 3)
    k, g = 9, 1.8
    for j in range(5):
        y = 4 + j*(k + g)
        x = 4 + (0, 4, 6, 9, 0)[j]
        n = (13, 12, 11, 10, 3)[j]
        for i in range(n):
            w = k
            if j == 4 and i == 1:
                w = 6*(k + g) - g
            if j == 4 and i == 2:
                x += 5*(k + g)
            keycap(s, x, y, 7, w, k, 3)
            x += w + g
    # The return key: an L across two rows, pressed lower than its neighbours.
    x = 4 + 13*(k + g) + 2
    keycap(s, x, 4 + (k + g), 7, 15, 2*k + g, 1.2, BOLD)
    s.line([(x + 10, 4 + 1.5*(k + g) + 2, 8.3), (x + 10, 4 + 2.5*(k + g), 8.3), (x + 4, 4 + 2.5*(k + g), 8.3)], BOLD)
    for j in (0, 3):
        keycap(s, x, 4 + j*(k + g), 7, 15, k, 3)
