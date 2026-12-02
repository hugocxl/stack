from scenes.redraws._s3 import BOLD, DETAIL, EDGE, drum_x, fy, oval, rrect, seg, tilt

DESCRIPTION = "A typewriter holds a freshly typed first page rolled up behind its platen."


def draw(s):
    W, D = 110, 74
    # The page rises out of the carriage and leans back.
    page = tilt(28, 18, 52, 74)
    s.face([page(u, v) for u, v in [(0, 0), (54, 0), (54, 56), (0, 56)]], EDGE)
    for k, v in enumerate(range(46, 20, -5)):
        seg(s, page, (6, v), (6 + (40 if k % 3 else 28), v), BOLD if k == 5 else DETAIL)
    # Body: a sloped keyboard deck in front of the carriage.
    s.box(0, 0, 0, W, D, 30, 6)
    end = drum_x(s, -10, W + 10, 18, 46, 8)
    for r in (5,):
        s.line([end(r*0.7, r*0.7), end(-r*0.7, -r*0.7)], DETAIL)
    s.box(-14, 14, 42, 4, 8, 8, 1.5)
    s.box(W + 10, 14, 42, 6, 8, 8, 1.5)
    s.box(-6, 10, 30, W + 12, 18, 8, 2)
    for j in (3, 2, 1, 0):
        for i in range(11 - (j % 2)):
            x = 10 + i*8.6 + (j % 2)*4.3
            y = D - 10 - j*9
            s.solid([(x + a, y + b) for a, b in oval(0, 0, 3, 3, count=20)[:-1]], 30, 3, crease=False)
    s.box(30, D - 8, 30, 50, 5, 2.4, 2)
    f = fy(0, D, 0)
    rrect(s, f, 8, 6, W - 16, 14, 3, DETAIL)
