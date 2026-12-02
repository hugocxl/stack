from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, front, lines, slab, squircle, tray

DESCRIPTION = "A signed consent form is lifted back out of its slot in a stacked mail sorter, under an X badge."


def letters(n):
    def inside(s, floor, w, d, h):
        x, y, z = floor(0, 0)
        for k in range(n):
            slab(s, front(x + 2, y + 4 + k*3, z), squircle(w - 4, h - 4, .5), .5)
    return inside


def draw(s):
    blk(s, 0, 0, 0, 98, 36, 2, 1)
    for j in range(2):
        for i in range(3):
            if (i, j) == (1, 1):
                tray(s, 4 + i*30, 0, 2 + j*26, 28, 36, 24, 1.4, letters(1))
            else:
                tray(s, 4 + i*30, 0, 2 + j*26, 28, 36, 24, 1.4, letters(2 + (i + j) % 2))
    form = front(38, 30, 28 + 14)
    slab(s, form, squircle(22, 30, .5), .6, BOLD)
    lines(s, form, 3, 25, (14, 10, 16), 4, DETAIL)
    s.line([form(3, 7), form(6, 9), form(9, 6), form(13, 9), form(16, 7)], BOLD)
    badge(s, "x", 96, 40, 62, 10)
