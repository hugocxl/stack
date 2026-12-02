from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, side

DESCRIPTION = "Three storage enclosures step down in size from a wide archive base to a small fast top tier, each with its own row of drive bays."


def draw(s):
    z = 0
    for i, (w, h, n) in enumerate(((140, 30, 8), (104, 26, 6), (68, 22, 4))):
        o = (140 - w)/2
        s.box(o, o, z, w, w*.7, h, 2, BOLD if i == 2 else EDGE)
        f = front(s, o, o + w*.7, z)
        bw = (w - 10)/n
        for k in range(n):
            f.rect(5 + k*bw, 4, bw - 2, h - 8, 1, DETAIL)
            f.line([(5 + k*bw + 2, h/2), (5 + k*bw + bw - 4, h/2)], GUIDE)
        side(s, o + w, o + w*.7, z).circle(8, h/2, 1.5, BOLD if i == 2 else DETAIL)
        z += h
