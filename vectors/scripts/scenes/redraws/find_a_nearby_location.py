from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, oval, seg, turned

DESCRIPTION = "A beacon post stands among city blocks, its coverage ring drawn on the streets around it."


def draw(s):
    s.box(-70, -60, 0, 140, 120, 3, 3)
    ring = [(a, b, 3) for a, b in oval(0, 0, 46, 46, count=120)]
    blocks = [(-62, -52, 36, 30, 22), (-18, -52, 36, 30, 12), (26, -52, 36, 30, 28),
              (-62, -14, 36, 26, 14), (26, -14, 36, 26, 10),
              (-62, 20, 36, 32, 18), (-18, 24, 36, 28, 8), (26, 20, 36, 32, 20)]
    s.line(ring, BOLD)
    for x, y, w, d, h in blocks:
        s.box(x, y, 3, w, d, h, 1)
        f = fy(x, y + d, 3)
        for k in range(1, int(w // 8) + 1):
            seg(s, f, (k*8 - 4, 3), (k*8 - 4, h - 3), DETAIL)
    for r in (12, 26):
        s.line([(a, b, 3) for a, b in oval(0, 0, r, r, count=80)], GUIDE)
    s.solid(oval(0, 0, 4, 4, count=30)[:-1], 3, 3, crease=False)
    s.tube([(0, 0, 6), (0, 0, 52)], 1.4, BOLD)
    turned(s, [(.1, -8), (8, 0), (.1, 8)], 0, 0, 60, ink=BOLD, steps=3)
