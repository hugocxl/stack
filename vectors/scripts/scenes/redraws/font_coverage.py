from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, rrect

DESCRIPTION = "A letterpress type case is filled compartment by compartment with metal sorts, one compartment still empty."


def draw(s):
    cols, rows, c, g = 7, 5, 14, 2.4
    W, D = cols*c + (cols + 1)*g, rows*c + (rows + 1)*g
    s.box(0, 0, 0, W, D, 8, 1.5)
    top = fz(0, 0, 8)
    for j in range(rows):
        for i in range(cols):
            x, y = g + i*(c + g), g + j*(c + g)
            rrect(s, top, x, y, c, c, .6, DETAIL)
            if (i, j) == (4, 2):
                rrect(s, top, x + 1.5, y + 1.5, c - 3, c - 3, .4, BOLD)
                continue
            n = 2 + (i*3 + j) % 3
            for k in range(n):
                s.box(x + 2 + k*(c - 4)/n, y + 4, 8, (c - 4)/n - 1, 6, 4, .3)
