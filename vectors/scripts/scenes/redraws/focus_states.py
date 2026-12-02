from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, keycap, oval, rrect

DESCRIPTION = "A control panel of round push buttons has one button raised inside a bold focus ring."


def draw(s):
    W, D = 120, 92
    s.box(0, 0, 0, W, D, 10, 4)
    top = fz(0, 0, 10)
    rrect(s, top, 5, 5, W - 10, D - 10, 2, DETAIL)
    for j in range(3):
        for i in range(4):
            x, y = 20 + i*26, 20 + j*26
            focus = (i, j) == (2, 1)
            s.line([(x + a, y + b, 10) for a, b in oval(0, 0, 10, 10, count=48)], DETAIL)
            if focus:
                s.line([(x + a, y + b, 10) for a, b in oval(0, 0, 12.5, 12.5, count=60)], BOLD)
                s.disk(x, y, 10, 8, 8, 8, ink=BOLD)
            else:
                s.disk(x, y, 10, 8, 8, 3)
            s.line([(x + a, y + b, 13 + 5*focus) for a, b in oval(0, 0, 5, 5, count=36)], DETAIL)
