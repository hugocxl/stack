from math import cos, pi, sin

from geometry import BOLD, DETAIL, EDGE, rounded
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "Three planning-poker cards stand in a card holder with different counts of pips, the chosen card raised."


def draw(s):
    # A wooden holder with one long slot; the cards stand square in the x-z plane, side by side.
    s.box(-58, -16, 0, 152, 22, 8, 3)
    s.line([(-52, -5, 8), (88, -5, 8)], DETAIL)
    cards = ((-4, -32, ((-12, 48), (12, 22))),
             (-4, 18, ((-12, 48), (0, 35), (12, 22))),
             (-4, 68, ((-12, 48), (12, 48), (0, 35), (-12, 22), (12, 22))))
    for i, (y, x, pips) in enumerate(cards):
        lift = 14 if i == 1 else 0
        at = left_face(x, y, 6 + lift)
        plate(s, at, rounded(-20, 0, 40, 64, 5), 3, (0, -1, 0), BOLD if i == 1 else EDGE)
        for u, v in pips:
            s.line([at(u + 3.3*c, v + 3.3*d) for c, d in
                    [(cos(k*pi/6), sin(k*pi/6)) for k in range(13)]], EDGE)
