from math import pi, sin

from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, ring_plate, rounded, xz, yz

DESCRIPTION = "A jagged waveform runs into a fixed comb on an audio deck and leaves it as one clean, continuous wave."


def draw(s):
    s.box(0, 0, 0, 140, 60, 9, 5)
    for x in (10, 18, 26):
        s.line([(x, 60, 3), (x + 4, 60, 3)], DETAIL)
    trace = xz(0, 30, 9)
    rough = (0, 9, -7, 4, -11, 12, -3, 8, -12, 5, -6, 10, -9, 3, 0)
    draw_on(s, trace, [(6 + 3.9*i, 24 + v*.9) for i, v in enumerate(rough)], EDGE)
    comb = yz(68, 54, 9)
    teeth = [(0, 0), (48, 0), (48, 42)]
    for k in range(6):
        u = 48 - 8*k
        teeth += [(u - 3, 42), (u - 3, 34), (u - 5, 34), (u - 5, 42)]
    teeth += [(0, 42)]
    slot = rounded(18, 14, 12, 20, 3)
    ring_plate(s, comb, teeth, [(u, v) for u, v in slot], 5)
    clean = [(70 + 1.6*i, 24 + 9*sin(i*pi/8)) for i in range(41)]
    draw_on(s, trace, clean, BOLD)
