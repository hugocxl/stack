from scenes.redraws._s4 import *

DESCRIPTION = "A compartment organizer holds design components, discs, blocks and arches, as one new component lowers into the empty slot."


def draw(s):
    W, D, H = 150, 104, 16
    cols, rows = 3, 2
    cw, cd = (W - 6)/cols, (D - 6)/rows
    s.box(0, 0, 0, W, D, 4, 4)
    for r in range(rows):
        for c in range(cols):
            s.box(3 + c*cw, 3 + r*cd, 4, cw, 2.5, H, .5)
            s.box(3 + c*cw, 3 + r*cd, 4, 2.5, cd, H, .5)

    def part(kind, cx, cy, z, ink=EDGE):
        if kind == 0:
            s.disk(cx, cy, z, 14, 14, 8, ink)
            s.ellipse(cx, cy, z + 8, 8, 8, DETAIL)
        elif kind == 1:
            s.box(cx - 15, cy - 13, z, 30, 26, 9, 3, ink)
            s.box(cx - 8, cy - 7, z + 9, 16, 14, 5, 2, ink)
        else:
            s.box(cx - 15, cy - 10, z, 30, 20, 7, 1, ink)
            arch = F(cx - 15, cy + 10, z + 7)
            slab(s, arch, [(0, 0)] + [(15 + 15*cos(radians(a)), 14*sin(radians(a))) for a in range(180, -1, -10)] +
                 [(30, 0)], 20, ink)
    for r in range(rows):
        for c in range(cols):
            cx, cy = 3 + c*cw + cw/2 + 1, 3 + r*cd + cd/2 + 1
            if (c, r) == (1, 1):
                rect(s, G(cx, cy, 4.2), -16, -14, 32, 28, 3, GUIDE, dashed=True)
                continue
            part((c + r) % 3, cx, cy, 4)
    s.box(W - 3, 0, 4, 3, D, H, .5)
    s.box(0, D - 3, 4, W, 3, H, .5)
    cx, cy = 3 + 1.5*cw + 1, 3 + 1.5*cd + 1
    for dx, dy in ((-15, 13), (15, 13), (15, -13)):
        s.line([(cx + dx, cy + dy, 6), (cx + dx, cy + dy, 26)], GUIDE, dashed=True)
    part(1, cx, cy, 30, BOLD)
