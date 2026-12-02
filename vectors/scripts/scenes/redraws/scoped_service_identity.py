from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line, rrect

DESCRIPTION = "An engraved service key hangs on a ring with a credential tag that carries a terminal prompt and one bracketed permission."


def draw(s):
    s.ring(0, 0, 0, 18, 18, 2.4, 3)
    # The key, lying flat: bow, shank and teeth.
    s.ring(26, 4, 0, 12, 12, 5, 6)
    s.box(36, 0, 0, 62, 8, 5, 1.5)
    for x, d in ((70, 6), (78, 4), (86, 7), (94, 5)):
        s.box(x, 8, 0, 4, d, 5, .5)
    s.line([(40, 4, 5.02), (94, 4, 5.02)], DETAIL)
    # Credential tag.
    s.box(-14, 22, 0, 52, 34, 4, 4, EDGE)
    t = ground(-14, 56, 4)
    s.ring(-6, 50, 0, 3, 3, 4.1, 1)
    line(s, t, [(8, 24), (12, 20), (8, 16)], BOLD)
    line(s, t, [(15, 16), (24, 16)], BOLD)
    line(s, t, [(10, 10), (8, 10), (8, 4), (10, 4)], EDGE)
    line(s, t, [(36, 10), (38, 10), (38, 4), (36, 4)], EDGE)
    line(s, t, [(13, 7), (33, 7)], DETAIL)
