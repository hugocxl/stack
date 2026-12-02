from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A shrink-wrapped pallet of cartons sits squarely inside a staging bay painted on the warehouse floor, its four corners marked in bold.'


def draw(s):
    b = slab(s, -20, -20, 0, 150, 130, 3, 4)
    t = b.top
    t.rect(14, 12, 122, 106, 0, GUIDE, dashed=True)
    for x, y, dx, dy in ((14, 12, 1, 1), (136, 12, -1, 1), (136, 118, -1, -1), (14, 118, 1, -1)):
        t.line([(x + dx*16, y), (x, y), (x, y + dy*16)], BOLD)
    for y in (6, 46, 86):
        block(s, 10, y, 3, 90, 12, 5)
    block(s, 10, 6, 8, 90, 92, 3)
    for k in range(7):
        s.line([(14 + k*13, 98, 11), (14 + k*13, 6, 11)], GUIDE) if False else None
    for j in range(2):
        for i in range(2):
            for k in range(2):
                c = block(s, 12 + i*43, 8 + k*44, 11 + j*30, 43, 44, 30)
                c.top.line([(21.5, 0), (21.5, 44)], DETAIL) if j == 1 else None
                if k == 1:
                    c.front.rect(4, 8, 12, 8, 1, DETAIL)
    for z in (20, 34, 48, 62):
        s.line([(12, 96, z), (98, 96, z), (98, 8, z)], GUIDE)
