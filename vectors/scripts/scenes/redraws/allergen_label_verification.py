from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, turned

DESCRIPTION = "A food jar's wraparound label lists its ingredients, the allergen line set bold and confirmed with a check badge."


def draw(s):
    r = 30
    turned(s, [(r, 0), (r, 64), (r - 4, 68), (r - 6, 70)], 0, 0, 0, steps=3)
    turned(s, [(r - 4, 70), (r - 4, 82)], 0, 0, 0, steps=1)
    s.ellipse(0, 0, 82, r - 4, r - 4, EDGE)
    for k in range(6):
        s.ellipse(0, 0, 72 + 2*k, r - 3.6, r - 3.6, DETAIL, -40, 130)
    for z in (12, 54):
        s.ellipse(0, 0, z, r + .1, r + .1, EDGE, -45, 135)
    for k, (a0, a1) in enumerate(((-10, 80), (-20, 100), (-20, 60), (-20, 95))):
        z = 46 - 8*k
        s.ellipse(0, 0, z, r + .1, r + .1, BOLD if k == 2 else DETAIL, a0, a1)
    badge(s, "check", 24, 34, 30, 9)
