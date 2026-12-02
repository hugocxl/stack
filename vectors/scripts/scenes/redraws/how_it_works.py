from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, oval, rrect, seg, turned

DESCRIPTION = "Three tool heads on a gantry rail hang over a conveyor carrying one part through three stages of assembly."


def part(s, x, y, stage, ink=EDGE):
    s.box(x, y, 8, 22, 22, 10, 1.5, ink=ink)
    if stage >= 1:
        s.line([(x + 11 + a, y + 11 + b, 18) for a, b in oval(0, 0, 4, 4, count=32)], DETAIL)
    if stage >= 2:
        s.disk(x + 11, y + 11, 18, 3.2, 3.2, 10, ink=ink)
        s.disk(x + 11, y + 11, 28, 5, 5, 2.5, ink=ink)


def draw(s):
    # Gantry rail behind and above the line.
    for x in (-6, 140):
        s.box(x, -8, 0, 6, 6, 92, 1)
    s.box(-6, -8, 92, 152, 6, 8, 1)
    # Conveyor belt.
    s.box(0, 0, 0, 140, 30, 8, 4)
    for x in range(8, 136, 8):
        s.line([(x, 30, 2), (x, 30, 6)], DETAIL)
    # Tool heads: a drill, a press and a nut driver, each on a carriage.
    for k, x in enumerate((24, 70, 116)):
        s.box(x - 7, -6, 82, 14, 8, 12, 1.5)
        s.box(x - 2, -2, 70, 4, 4, 12, .5)
        s.box(x - 8, 3, 60, 16, 16, 12, 2)
        if k == 0:
            turned(s, [(.1, 0), (1.5, 4), (2, 12)], x, 11, 44)
        elif k == 1:
            s.disk(x, 11, 50, 4, 4, 10)
        else:
            turned(s, [(4.5, 0), (4.5, 7), (2.5, 10)], x, 11, 50, ink=BOLD)
        s.line([(x, 11, 40), (x, 11, 34)], GUIDE, dashed=True)
    for k, x in enumerate((13, 59, 105)):
        part(s, x, 0, k, BOLD if k == 2 else EDGE)
