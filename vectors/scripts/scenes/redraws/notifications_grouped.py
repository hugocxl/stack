from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import BOLD, Scene, rounded
from scenes.redraws._kit import _screen, badge
from scenes.redraws._w5 import bell_mark, panel

DESCRIPTION = 'A desk receipt spike holds a stack of notification slips together, the top slip printed with a bell.'


def draw(s):
    s.disk(0, 0, 0, 34, 34, 6)
    for k in range(5):
        t = top(s, -26 + (k % 2)*2, 22 - (k % 3)*1.5, 6 + k*3)
        ink = BOLD if k == 4 else EDGE
        t.raised(rr(52, 44, 1), 1, ink)
    tt = top(s, -26, 22, 19)
    b = tt.at(18, 22)
    b.line([(-6, -6), (6, -6)], BOLD)
    b.line([(-5, -6), (-5, 1), (-3, 6), (0, 7), (3, 6), (5, 1), (5, -6)], BOLD)
    tt.rules(32, 34, [14, 10], 5)
    tt.line([(6, 8), (46, 8)], DETAIL)
    s.tube([(0, 0, 20), (0, 0, 64)], 1)
    s.line([(0, 0, 64), (0, 0, 70)], DETAIL)


# Shared with other figures.
def bell_emblem(s, face, x, z, scale):
    bell_mark(s, face, x, z, scale, BOLD)
    s.line([face(x + u*scale, z + v*scale)
            for u, v in ((-3.5, -10), (-2, -12.5), (2, -12.5), (3.5, -10))], BOLD)


def bell_badge(s, center, radius):
    # Keep the kit's facing rim and use the same bell emblem as the cards.
    rim = Scene()
    badge(rim, "exclaim", *center, radius)
    s.layers.extend(layer for layer in rim.layers if layer[2] != BOLD)
    bell_emblem(s, lambda u, v: _screen(*center, u, v), 0, -.5, radius*.043)
