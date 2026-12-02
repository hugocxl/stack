from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import EDGE, oval
from scenes.redraws._w2 import closed_outline, printed_glyph, rule, standing_notebook

DESCRIPTION = 'A house key on a tagged ring lies on a move-in checklist clipboard with three checkboxes, the first one ticked.'


def draw(s):
    pf, (w, h) = clipboard(s, top(s, 0, 112, 0), 86, 112)
    pf.rect(6, h - 16, 30, 8, 1.2, DETAIL)
    for i in range(3):
        checkbox(pf, 6, h - 34 - i*14, 8, i == 0, EDGE)
        pf.rules(20, h - 30 - i*14, [40 - i*6], 5)
    k = pf.at(18, 10, 1)
    k.raised(circ(0, 0, 9), 2.4, BOLD)
    kk = k.at(0, 0, 2.4)
    kk.circle(0, 0, 3.6, BOLD)
    kk.raised([(8, -3), (40, -3), (40, 1), (37, 1), (37, 4), (32, 4), (32, 1), (28, 1), (28, 3), (24, 3), (24, 3), (8, 3)], 1.2, BOLD)
    s.tube([pf.p(14 + 7*cos(radians(a)), 2 + 7*sin(radians(a)), 3) for a in range(0, 361, 15)], .8)
    t = pf.at(-4, -18, 1)
    t.raised([(0, 0), (16, 0), (20, 6), (16, 12), (0, 12)], .8).circle(15, 6, 1.4, DETAIL)


# Shared with other figures.
def key_outline(s, point, x, z, size, ink=EDGE):
    """Print the key's bow, shaft, teeth and the opening through its bow."""
    profile = oval(-.48, 0, .37, .33, 25, 335, 36)
    profile += [(.81, -.14), (.91, -.03), (.91, .09), (.67, .09),
                (.67, .28), (.43, .28), (.43, .09), (.23, .09),
                (.23, .23), (.05, .23), (.05, .14)]
    closed_outline(s, point, [(x + u*size, z + v*size) for u, v in profile], ink)
    closed_outline(s, point, oval(x - .50*size, z, .13*size, .13*size), ink)


def checklist(s, point, x, z, width, *, marked):
    for i in range(3):
        y = z - i*15
        closed_outline(s, point, [(x, y), (x + 8, y), (x + 8, y + 8), (x, y + 8)], EDGE)
        if i in marked:
            printed_glyph(s, point, "check", x + 4, y + 4, 4.6, EDGE)
        rule(s, point, x + 15, y + 4, width - i*5)
