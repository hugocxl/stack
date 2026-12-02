from scenes.redraws._s4 import *

DESCRIPTION = "A large wire paperclip holds a small photo to the margin of a ruled text sheet lying flat."


def draw(s):
    p = sheet(s, 0, 0, 0, 110, 140, fold=14)
    lines(s, p, 10, 120, [54, 70, 64, 72, 40], 8)
    lines(s, p, 10, 66, [86, 80, 88, 60, 74, 50], 8)
    q = G(52, 140 - 82, 1.4)
    slab(s, q, squircle(52, 40, 1), 1)
    photo(s, q, 3, 3, 46, 34, DETAIL)
    clip = G(0, 140, 4)
    w = 6
    pts = [(78, 70), (78, 128), *arc(72, 128, 6, 0, 180, 10), (66, 76), *arc(72, 76, 6, 180, 360, 10),
           (78, 76), (78, 118)]
    pts = [(86, 66), (86, 130), *arc(78, 130, 8, 0, 180, 12)[1:], (70, 74), *arc(76, 74, 6, 180, 360, 10)[1:],
           (82, 120)]
    s.tube([clip(u, v) for u, v in pts], 1.4, BOLD)
