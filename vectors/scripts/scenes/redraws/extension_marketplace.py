from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, oval, rrect, seg

DESCRIPTION = "A wall rail holds a row of tool cartridges with differently shaped tips, one lifted out of its clip."


def cartridge(s, x, y, z, tip, ink=EDGE):
    s.box(x, y, z, 14, 14, 34, 3, ink=ink)
    f = fy(x, y + 14, z)
    rrect(s, f, 3, 14, 8, 14, 1.5, DETAIL)
    seg(s, f, (3, 6), (11, 6))
    if tip == 0:
        s.disk(x + 7, y + 7, z - 8, 3, 3, 8, ink=ink)
    elif tip == 1:
        s.solid(oval(x + 7, y + 7, 5, 5, count=30)[:-1], z - 6, 6, top=oval(x + 7, y + 7, 1, 1, count=30)[:-1], ink=ink, crease=False)
    elif tip == 2:
        s.box(x + 2, y + 5, z - 7, 10, 4, 7, .6, ink=ink)
    else:
        s.box(x + 4, y + 4, z - 9, 6, 6, 9, 1, ink=ink)


def draw(s):
    s.box(-4, -8, 30, 120, 6, 50, 1)
    s.box(-4, -2, 58, 120, 8, 6, 1)
    for k in range(6):
        x = 2 + k*18
        s.box(x + 3, 4, 52, 8, 4, 6, 1)
        if k == 3:
            s.line([(x, 8, 28), (x + 14, 8, 28)], GUIDE, dashed=True)
            continue
        cartridge(s, x, 2, 30, k % 4)
    cartridge(s, 56, 14, 4, 1, BOLD)
