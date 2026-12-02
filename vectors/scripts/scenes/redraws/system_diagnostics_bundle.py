from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, top

DESCRIPTION = "A padded diagnostics case is zipped shut along its lid with a bold pull tab, a pulse trace stitched across its front."


def draw(s):
    W, D, H = 140, 80, 50
    s.box(0, 0, 0, W, D, H, 12)
    s.line([(x, y, H) for x, y in __import__("geometry").rounded(6, 6, W - 12, D - 12, 8)] + [(6 + 8*1.42, 6, H)], DETAIL)
    t = top(s, 0, D, H)
    for k in range(30):
        t.line([(12 + k*4, D - 6.5), (12 + k*4, D - 9)], GUIDE)
    t.key(96, D - 16, 12, 8, 2, 2, BOLD)
    f = front(s, 0, D, 0)
    f.line([(16, 24), (50, 24), (56, 38), (64, 10), (72, 32), (78, 24), (124, 24)], BOLD)
    f.rect(10, 6, 120, 38, 6, GUIDE, dashed=True)
