from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, keys, rrect, seg, tilt

DESCRIPTION = "A freestanding cash machine kiosk has a screen, a keypad on its sloped shelf and a banknote sliding from its slot."


def draw(s):
    W, D = 60, 44
    s.box(0, 0, 0, W, D, 100, 3)
    s.box(-2, -2, 100, W + 4, D + 8, 10, 2)
    f = fy(0, D, 0)
    rrect(s, f, 8, 66, W - 16, 26, 2, EDGE)
    rrect(s, f, 11, 69, W - 22, 20, 1, DETAIL)
    seg(s, f, (16, 80), (40, 80), BOLD)
    rrect(s, f, 14, 30, W - 28, 6, 1.5, EDGE)
    rrect(s, f, 8, 6, W - 16, 18, 2, DETAIL)
    # Keypad shelf, a small box jutting out.
    s.box(6, D, 46, W - 12, 14, 6, 1.5)
    top = lambda u, v: (6 + u, D + v, 52)
    keys(s, top, 4, 3, 10, 2, 5, 3, 1.4)
    # The banknote slides out of the slot.
    s.face([(16, D, 33), (W - 16, D, 33), (W - 16, D + 14, 30), (16, D + 14, 30)], BOLD)
    s.line([(22, D + 6, 31.7), (W - 22, D + 6, 31.7)], DETAIL)
