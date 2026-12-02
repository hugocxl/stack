from scenes.redraws._s1 import BOLD, DETAIL, EDGE, slab, top

DESCRIPTION = "A jigsaw puzzle lies nearly assembled on its board while the last piece drops into the one gap."


def piece(i, j, p=16, knob=3.2):
    """Piece outline with alternating knobs along its right and front edges."""
    from math import cos, radians, sin
    x, y = i*p, j*p
    out = [(x, y), (x + p, y)]
    sgn = 1 if (i + j) % 2 else -1
    out += [(x + p, y + p*.35)] + [(x + p + sgn*(knob + knob*cos(radians(a))), y + p/2 + knob*sin(radians(a)))
                                   for a in range(-150, 151, 30)] + [(x + p, y + p*.65), (x + p, y + p)]
    out += [(x + p*.65, y + p)] + [(x + p/2 + knob*cos(radians(a)), y + p - sgn*(knob + knob*sin(radians(a))))
                                   for a in range(-60, 241, 30)][::-1] + [(x + p*.35, y + p), (x, y + p)]
    return out


def draw(s):
    s.box(-6, -6, 0, 92, 76, 3, 2)
    board = top(0, 0, 3)
    gap = (3, 2)
    for j in range(4):
        for i in range(5):
            if (i, j) != gap:
                slab(s, top(0, 0, 4.4), piece(i, j), 1.4)
    slab(s, top(0, 0, 26), piece(*gap), 1.4, BOLD)
    s.line([(3*16 + 8, 2*16 + 8, 6), (3*16 + 8, 2*16 + 8, 24)], DETAIL, dashed=True)
