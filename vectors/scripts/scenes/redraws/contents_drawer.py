from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, front, rr, seg, tray

DESCRIPTION = "A chest of drawers has its top drawer pulled open to show neatly divided contents inside."


def pull(s, at, u, v, ink=EDGE):
    seg(s, at, [(u - 8, v), (u - 7, v - 2), (u + 7, v - 2), (u + 8, v)], ink)


def contents(s, floor, w, d, h):
    x, y, z = floor(0, 0)
    for k in range(1, 3):
        s.face([(x + k*w/3, y, z), (x + k*w/3, y + d, z), (x + k*w/3, y + d, z + h), (x + k*w/3, y, z + h)], EDGE)
    s.face([(x, y + d/2, z), (x + w, y + d/2, z), (x + w, y + d/2, z + h), (x, y + d/2, z + h)], EDGE)
    for k in range(3):
        cyl(s, x + 6 + k*7, y + 8, z, 3, 6)
    blk(s, x + w/3 + 4, y + 4, z, 18, 12, 5, 1)
    blk(s, x + 2*w/3 + 3, y + d/2 + 3, z, 20, 14, 7, 1, BOLD)


def draw(s):
    for x, y in ((4, 46), (86, 46), (86, 4)):
        blk(s, x, y, 0, 4, 4, 8, .5)
    blk(s, 0, 0, 8, 90, 50, 72, 1.5)
    s.box(-2, -2, 80, 94, 54, 3, 1.5)
    fr = front(0, 50, 8)
    for v in (4, 26):
        rr(s, fr, 3, v, 84, 20, 1.5, EDGE)
        pull(s, fr, 45, v + 12)
    s.face([fr(3, 48), fr(87, 48), fr(87, 68), fr(3, 68)], DETAIL)
    tray(s, 3, 50, 56, 84, 38, 12, 1.5, contents)
    pull(s, front(3, 88, 56), 42, 8, BOLD)
