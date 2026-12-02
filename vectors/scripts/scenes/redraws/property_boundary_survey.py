from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, hcyl, panel, slab, turned

DESCRIPTION = "A surveyor's theodolite on a tripod sights a striped ranging pole across a staked plot, the boundary line in bold."


def stake(s, x, y):
    block(s, x - 2, y - 2, 3, 4, 4, 14)
    panel(s, x + 2, y + 1, 12, 8, 4, .4, 0)


def draw(s):
    g = slab(s, -40, -40, 0, 170, 140, 3, 3)
    for k in range(9):
        g.line([(4 + k*4, 144 - k*3), (8 + k*4, 141 - k*3)], DETAIL)
    pts = [(-24, 84), (114, 84), (114, -24)]
    g.line([(x + 40, y + 40) for x, y in pts], BOLD, dashed=True)
    g.line([(16, 16), (154, 16)], DETAIL, dashed=True)
    for x, y in pts:
        stake(s, x, y)
    for k in range(6):
        block(s, 112, -26, 3 + k*14, 4, 4, 14, 0, BOLD if k % 2 else EDGE)
    for dx, dy in ((-22, -10), (20, -12), (2, 22)):
        s.tube([(30 + dx, 30 + dy, 3), (30, 30, 80)], 1.4, EDGE)
    turned(s, [(10, 0), (10, 3), (6, 4)], 30, 30, 80)
    block(s, 20, 20, 84, 20, 20, 7, 2)
    for x in (20, 35):
        block(s, x, 25, 91, 5, 10, 22, 1)
    hcyl(s, 24, 30, 106, 7.5, 34, "x")
    hcyl(s, 58, 30, 106, 9, 5, "x")
    hcyl(s, 17, 30, 106, 5.5, 7, "x")
    block(s, 25, 26, 116, 10, 8, 4, 1)
