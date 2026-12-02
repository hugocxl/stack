from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, fz, rrect, seg, tilt
from scenes.redraws._sf import plate

DESCRIPTION = "A memory module lies by an open wheelie bin while one unused chip drops into the bin."


def chip(s, x, y, z, ink=EDGE):
    s.box(x, y, z, 14, 10, 2.4, .6, ink=ink)
    for k in range(5):
        s.line([(x + 2 + k*2.6, y + 10, z + 1), (x + 2 + k*2.6, y + 11.5, z)], DETAIL)


def draw(s):
    # Memory module: board with chips and a gold edge.
    s.box(0, 20, 0, 92, 30, 2, .6)
    for k in range(5):
        if k == 3:
            s.line([(4 + k*17, 26, 2), (18 + k*17, 26, 2), (18 + k*17, 36, 2), (4 + k*17, 36, 2), (4 + k*17, 26, 2)], GUIDE, dashed=True)
            continue
        chip(s, 4 + k*17, 26, 2)
    top = fz(0, 20, 2)
    for k in range(1, 30):
        seg(s, top, (k*3, 26), (k*3, 30), DETAIL)
    # Wheelie bin behind and right, lid tipped open.
    bx, by = 104, -6
    lid = tilt(bx - 2, by - 2, 62, 76)
    plate(s, lid, [(0, 0), (44, 0), (44, 40), (0, 40)], 2, (0, -1, 0))
    s.line([lid(4, 36), lid(40, 36)], DETAIL)
    s.solid([(bx, by), (bx + 40, by), (bx + 40, by + 40), (bx, by + 40)], 0, 62,
            top=[(bx - 2, by - 2), (bx + 42, by - 2), (bx + 42, by + 42), (bx - 2, by + 42)])
    s.line([(bx - 2 + 3, by + 42, 62), (bx + 42 - 3, by + 42, 62)], DETAIL)
    f = fy(bx, by + 40, 0)
    rrect(s, f, 6, 46, 28, 6, 1.5, DETAIL)
    for wy in (by + 6, by + 34):
        s.disk(bx + 40, wy, 3, 3, 3, 3)
    chip(s, bx + 14, by + 16, 80, BOLD)
    s.line([(bx + 21, by + 21, 78), (bx + 21, by + 21, 66)], GUIDE, dashed=True)
