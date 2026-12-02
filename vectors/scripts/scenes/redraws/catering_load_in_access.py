from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, front, leg, seg, slab

DESCRIPTION = "A hand truck stacked with catering crates rolls toward a loading dock whose roller shutter is raised."


def draw(s):
    slab(s, front(0, 0, 0), [(0, 0), (110, 0), (110, 96), (0, 96)], 6)
    blk(s, 0, 0, 0, 110, 40, 24, 1)
    for x in (8, 94):
        blk(s, x, 40, 8, 8, 4, 12, 1)
    wall = front(0, .1, 24)
    s.face([wall(20, 0), wall(90, 0), wall(90, 56), wall(20, 56)], DETAIL)
    blk(s, 16, 0, 80, 78, 10, 12, 2)
    for k in range(4):
        seg(s, front(16, 10, 80), [(2, 2 + k*2.5), (76, 2 + k*2.5)], DETAIL)
    for k in range(3):
        s.line([(20, .2, 24 + 10 + k*14), (90, .2, 24 + 10 + k*14)], DETAIL)
    x, y = 60, 70
    s.box(x, y, 0, 26, 8, 2, .6)
    leg(s, x + 2, y + 1, 2, 62, 1.4)
    leg(s, x + 24, y + 1, 2, 62, 1.4)
    s.tube([(x + 2, y + 1, 62), (x + 24, y + 1, 62)], 1.4, EDGE)
    for k in range(3):
        blk(s, x + 1, y - 18, 2 + k*16, 24, 18, 15, 1, BOLD if k == 2 else EDGE)
        seg(s, front(x + 1, y, 2 + k*16), [(6, 10), (18, 10)], DETAIL)
    for xx in (x + 2, x + 24):
        from scenes.redraws._s1 import rod_y
        rod_y(s, y + 4, y + 8, xx, 6, 6)
