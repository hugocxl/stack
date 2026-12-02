from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fx, fy, rrect, seg, tilt

DESCRIPTION = "A festival washroom cabin stands on a deck reached by a railed ramp."


def draw(s):
    # The cabin on its deck.
    s.box(0, 0, 0, 56, 56, 8, 1)
    s.box(6, 4, 8, 40, 36, 66, 1.5)
    roof = tilt(4, 44, 74, 10)
    s.face([roof(u, v) for u, v in [(0, 0), (44, 0), (44, 42), (0, 42)]], EDGE)
    s.face([(48, 44, 74), (48, 44 - 42*.985, 74 + 42*.174), (48, 44 - 42*.985, 72), (48, 44, 72)], EDGE)
    door = fy(6, 40, 8)
    rrect(s, door, 9, 2, 22, 52, 1.2, EDGE)
    s.line([door(26, 26), door(26, 32)], DETAIL)
    rrect(s, door, 15, 44, 10, 4, 1, BOLD)
    side = fx(46, 40, 8)
    for v in (56, 59, 62):
        seg(s, side, (8, v), (28, v), DETAIL)
    # The ramp runs down along +x from the deck edge, with a rail on its near side.
    x0, x1, y0, y1 = 56, 120, 34, 54
    s.face([(x0, y1, 8), (x1, y1, 0), (x0, y1, 0)], EDGE)
    s.face([(x0, y0, 8), (x0, y1, 8), (x1, y1, 0), (x1, y0, 0)], BOLD)
    for k in range(1, 8):
        x = x0 + k*8
        z = 8 - 8*k/8
        s.line([(x, y0 + 1, z), (x, y1 - 1, z)], DETAIL)
    for x in (x0 + 2, x0 + 32, x1 - 2):
        z = 8 - 8*(x - x0)/(x1 - x0)
        s.line([(x, y1, z), (x, y1, z + 20)], EDGE)
    s.tube([(x0 + 2, y1, 8 - 8*2/64 + 20), (x1 - 2, y1, 8 - 8*62/64 + 20)], 1.2)
    for x in (x0 + 2, x1 - 2):
        z = 8 - 8*(x - x0)/(x1 - x0)
        s.line([(x, y0, z), (x, y0, z + 20)], DETAIL)
    s.line([(x0 + 2, y0, 8 - 8*2/64 + 20), (x1 - 2, y0, 8 - 8*62/64 + 20)], DETAIL)
