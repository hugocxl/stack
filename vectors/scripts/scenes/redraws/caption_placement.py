from geometry import BOLD, EDGE, rounded
from scenes.redraws._w3 import Surface, play

from scenes.redraws._s1 import (BOLD, DETAIL, EDGE, GUIDE, blk, circ, front, rr, seg, slab, squircle)

DESCRIPTION = "A television on a media console shows a landscape with a boxed subtitle set inside the lower safe area."


def video_frame(s, origin=(0, 0, 0), *, safe_area=False):
    face = Surface(s, origin, rise=(-.3, .95), back=(0, -.95, -.3),
                   across=(.94, -.34))
    face.plate(rounded(0, 0, 115, 70, 6), 10)
    face.rect(6, 6, 103, 58, 3, EDGE)
    play(face, 57, 46, 16, EDGE, aligned=True)
    if safe_area:
        for x, dx in ((14, 1), (101, -1)):
            for v, dv in ((13, 1), (57, -1)):
                face.stroke([(x, v + dv * 7), (x, v), (x + dx * 8, v)], EDGE)
    face.rect(26, 16, 63, 16, 3, EDGE)
    face.rules(33, 26, [48, 35], gap=5, ink=BOLD)
    return face



def draw(s):
    blk(s, 0, 0, 0, 120, 34, 20, 2)
    console = front(0, 34, 0)
    for u in (3, 61):
        rr(s, console, u, 3, 56, 14, 1.5, EDGE)
        seg(s, console, [(u + 22, 12), (u + 34, 12)], DETAIL)
    blk(s, 44, 10, 20, 32, 14, 2, 3)
    s.box(57, 14, 22, 6, 4, 6, 1)
    tv = front(8, 16, 26)
    slab(s, tv, squircle(104, 62, 3), 3)
    rr(s, tv, 3, 3, 98, 56, 1.5, DETAIL)
    seg(s, tv, [(3, 24), (24, 42), (38, 30), (56, 48), (80, 26), (101, 36)], DETAIL)
    circ(s, tv, 80, 47, 4.5, DETAIL)
    rr(s, tv, 10, 8, 84, 46, 1, GUIDE, dashed=True)
    rr(s, tv, 26, 11, 52, 11, 2, BOLD)
    seg(s, tv, [(31, 17.5), (73, 17.5)], EDGE)
    seg(s, tv, [(38, 14.5), (66, 14.5)], DETAIL)
