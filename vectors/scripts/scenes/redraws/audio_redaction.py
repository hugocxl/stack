from math import cos, pi, sin

from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, ring_plate, rounded, slab, xz

DESCRIPTION = "A cassette's tape window shows its waveform with one section covered by a solid redaction bar."


def draw(s):
    face = slab(s, xz(0, 0, 0), rounded(0, 0, 120, 76, 5), 9)
    draw_on(s, face, loop(rounded(8, 8, 104, 60, 3)), DETAIL)
    draw_on(s, face, loop([(26, 0), (94, 0), (88, 14), (32, 14)]), EDGE)
    for u in (40, 80):
        draw_on(s, face, circle(u, 4, 2, n=14), DETAIL)
    for u in (30, 90):
        ring_plate(s, xz(0, 0.1, 0), circle(u, 38, 12, n=40), circle(u, 38, 5, n=24), .1)
        for k in range(6):
            a = k*pi/3
            draw_on(s, face, [(u + 5*sin(a), 38 + 5*cos(a)), (u + 7*sin(a), 38 + 7*cos(a))], DETAIL)
    draw_on(s, face, loop(rounded(44, 30, 32, 16, 2)), EDGE)
    wave = [(46 + k*.7, 38 + 5*sin(k*.9)*sin(k*.13)) for k in range(41)]
    draw_on(s, face, wave, DETAIL)
    s.face([(54, .4, 33), (66, .4, 33), (66, .4, 43), (54, .4, 43)], BOLD)
    draw_on(s, face, loop(rounded(14, 56, 92, 7, 2)), DETAIL)
