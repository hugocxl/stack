from math import cos, radians, sin

from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, rounded, tube, xz, yz

DESCRIPTION = "Mobile archive shelving units stand on floor rails, the end unit's three-spoke crank wheel turned to roll it aside."


def unit(s, x, crank=False):
    W, D, H = 34, 100, 96
    s.box(x, 0, 0, W, D, H, 2)
    end = yz(x + W, D, 0)
    draw_on(s, end, loop(rounded(5, 5, D - 10, H - 10, 2)), DETAIL)
    front = xz(x, D, 0)
    for v in (24, 48, 72):
        draw_on(s, front, [(2, v), (W - 2, v)], DETAIL)
    if crank:
        cy, cz, r, out = D/2, H*.55, 26, x + W + 9
        tube(s, [(x + W, cy, cz), (out, cy, cz)], 2.4)
        rim = [(out, cy + r*cos(radians(a)), cz + r*sin(radians(a))) for a in range(0, 361, 6)]
        for a in (90, 210, 330):
            tube(s, [(out, cy, cz), (out, cy + r*cos(radians(a)), cz + r*sin(radians(a)))], 1.4, BOLD)
        tube(s, rim, 2, BOLD)
        tube(s, [(out, cy, cz + r), (out + 10, cy, cz + r)], 2, BOLD)


def draw(s):
    for y in (12, 88):
        s.box(-10, y - 2, 0, 150, 4, 2, 1)
    for k in range(3):
        unit(s, k*38, crank=k == 2)
