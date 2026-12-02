from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg

DESCRIPTION = "A parts cabinet keeps duplicate parts in open bins on its top shelf, right above a deep stock drawer."


def draw(s):
    W, D = 92, 44
    s.box(0, 0, 0, W, D, 34, 1.5)
    front = fy(0, D, 0)
    rrect(s, front, 4, 4, W - 8, 26, 1.5, DETAIL)
    rrect(s, front, W/2 - 9, 20, 18, 4, 1, EDGE)
    # Uprights and a shelf above the drawer.
    s.box(0, 0, 34, 4, D, 30, .8)
    s.box(0, 0, 34, W, 3, 30, .8)
    s.box(0, 0, 64, W, D, 3, 1)
    # Four open bins, each holding the same small part.
    for k in range(4):
        x = 8 + k*21
        ink = BOLD if k == 1 else EDGE
        s.box(x, 10, 34, 18, 30, 12, 1.2, ink=ink)
        s.line([(x + 2, 12, 46), (x + 16, 12, 46), (x + 16, 38, 46)], DETAIL)
        for dx in (4, 10):
            s.box(x + dx, 16, 46, 4.5, 4.5, 3, .8)
        f = fy(x, 40, 34)
        rrect(s, f, 4, 4, 10, 4, .8, DETAIL)
    s.box(W - 4, 0, 34, 4, D, 30, .8)
