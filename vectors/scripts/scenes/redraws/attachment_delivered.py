from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, leaning, loop, rounded, slab, tube

DESCRIPTION = "A wire paperclip holds a small photo to a document leaning in a desk stand, a check badge at its lower corner."

LEAN = .3


def attachment(s):
    """The clipped document in its stand; returns where a state badge goes."""
    s.box(-6, -24, 0, 92, 34, 5, 3)
    s.box(-6, 4, 5, 92, 4, 8, 1.5)
    face = slab(s, leaning(0, 0, 5, LEAN), rounded(0, 0, 80, 104, 2), 1.2)
    for k in range(9):
        draw_on(s, face, [(10, 54 - 5.6*k), (10 + (60 if k % 4 else 38), 54 - 5.6*k)], DETAIL)
    draw_on(s, face, [(10, 92), (46, 92)], EDGE)
    photo = slab(s, leaning(0, 2.2, 5, LEAN), rounded(44, 62, 32, 36, 1.5), .8)
    draw_on(s, photo, loop(rounded(47, 70, 26, 25, 1)), DETAIL)
    draw_on(s, photo, [(48, 71), (56, 82), (62, 77), (72, 71)], DETAIL)
    lift = lambda u, v, w: tuple(p + w*n for p, n in zip(photo(u, v), (0, .96, .29)))
    path = [(51, 78), (51, 104), (54, 108), (58, 108), (61, 104), (61, 84), (59, 82), (57, 84), (57, 100)]
    tube(s, [lift(u, v, 1.2) for u, v in path], 1.3, BOLD)
    return face(76, 8)[0], face(76, 8)[1] + 6, face(76, 8)[2]


def draw(s):
    badge(s, "check", *attachment(s), 11)
