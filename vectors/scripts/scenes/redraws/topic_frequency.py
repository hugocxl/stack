from scenes.redraws._s9 import BOLD, DETAIL, EDGE, lean, side

DESCRIPTION = "A small receipt printer feeds out a tally with three topic rows and bars of unequal length."


def draw(s):
    W, D, H = 96, 58, 30
    s.box(0, 0, 0, W, D, H, 6)
    slip = lean(s, 14, 26, H, 12)
    teeth = [(68 - 4*i, 88 + (2.5 if i % 2 else 0)) for i in range(18)]
    slip.plate([(0, 0), (68, 0), (68, 88), *teeth[1:], (0, 88)], .8)
    for i, (n, ink) in enumerate(((50, BOLD), (30, EDGE), (18, EDGE))):
        v = 68 - i*18
        slip.rect(6, v - 2, 6, 6, 1, DETAIL)
        slip.rect(16, v - 2, n, 6, 1.2, ink)
    slip.rules(6, 14, [56, 40], 5)
    s.box(10, 22, H, 76, 8, 2, 1)
    face = side(s, W, D, 0)
    face.circle(12, 15, 3, DETAIL)
    face.rect(22, 12, 26, 5, 2, DETAIL)
