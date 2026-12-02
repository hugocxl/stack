from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fx, fy, fz, oval, rrect, seg

DESCRIPTION = "A network gateway with antennas routes one bold cable out of a row of ports while two others run elsewhere."


def draw(s):
    W, D, H = 96, 56, 18
    for x in (14, 82):
        s.tube([(x, 6, H + 2), (x, 6, H + 46)], 2.2)
        s.disk(x, 6, H, 4.5, 4.5, 3)
    s.box(0, 0, 0, W, D, H, 5)
    top = fz(0, 0, H)
    for k in range(10):
        seg(s, top, (26 + k*4.5, 16), (26 + k*4.5, 40))
    front = fy(0, D, 0)
    for k in range(5):
        rrect(s, front, 8 + k*9, 5, 6, 6, .8, DETAIL)
        s.line([front(9.5 + k*9 + a, 14 + b) for a, b in oval(0, 0, .8, .8, count=12)], DETAIL)
    rrect(s, front, 66, 5, 20, 7, 1.5, DETAIL)
    # Cables run out of three ports along the floor, each on an axis.
    s.tube([(11, D, 8), (11, D + 8, 3), (11, D + 40, 1.5)], 1.2)
    s.tube([(29, D, 8), (29, D + 14, 2), (29, D + 20, 1.5), (-20, D + 20, 1.5)], 1.2)
    s.tube([(47, D, 8), (47, D + 10, 2), (47, D + 22, 1.5), (110, D + 22, 1.5)], 1.6, BOLD)
    s.disk(110, D + 22, 0, 4, 4, 4, ink=BOLD)
