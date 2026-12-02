from math import cos, radians, sin

from scenes.redraws._kit import _strokes
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, rounded, slab, xy, xz

DESCRIPTION = "A desk dial meter's thick arc scale is filled three quarters of the way, its needle resting at the end of the fill beside a bold check."


def band(a0, a1, r, w):
    return ([((r + w/2)*cos(radians(a)), (r + w/2)*sin(radians(a))) for a in range(a0, a1 + 1, 3)] +
            [((r - w/2)*cos(radians(a)), (r - w/2)*sin(radians(a))) for a in range(a1, a0 - 1, -3)])


def draw(s):
    s.box(0, -30, 0, 120, 30, 100, 6)
    face = xz(0, 0, 0)
    draw_on(s, face, loop(rounded(6, 6, 108, 88, 4)), DETAIL)
    cx, cz = 60, 42
    for k in range(13):
        a = radians(200 - 220*k/12)
        draw_on(s, face, [(cx + 42*cos(a), cz + 42*sin(a)), (cx + (46 if k % 3 else 48)*cos(a), cz + (46 if k % 3 else 48)*sin(a))], DETAIL)
    draw_on(s, face, [(cx + x, cz + y) for x, y in band(-20, 200, 34, 10)] + [(cx + 39*cos(radians(-20)), cz + 39*sin(radians(-20)))], DETAIL)
    slab(s, xz(cx, 0, cz), band(35, 200, 34, 10), -1.6, BOLD)
    a = radians(35)
    draw_on(s, face, [(cx, cz), (cx + 30*cos(a), cz + 30*sin(a))], EDGE)
    draw_on(s, face, circle(cx, cz, 3.4, n=20), EDGE)
    for stroke in _strokes("check", 9):
        draw_on(s, face, [(cx + u, 18 + v) for u, v in stroke], BOLD)
    for u in (20, 100):
        draw_on(s, face, circle(u, 12, 2.4, n=16), DETAIL)
