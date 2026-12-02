from geometry import BOLD, EDGE
from scenes.redraws._s1 import DETAIL, blk, rbox, seg, top

DESCRIPTION = "A collapsible storage crate has its two long walls folded flat inward, the last end wall folding down in bold."


def disclosure(face, u, v, *, up, size=8):
    """Print an open disclosure chevron on a control surface."""
    spread = size*.65
    sign = 1 if up else -1
    face.line([(u - size, v - sign*spread/2), (u, v + sign*spread/2),
               (u + size, v - sign*spread/2)], BOLD)



def draw(s):
    from scenes.redraws._s1 import tray
    blk(s, 0, 0, 0, 90, 56, 4, 2)
    s.face([(0, 0, 4), (90, 0, 4), (90, 0, 34), (0, 0, 34)], EDGE)
    s.face([(0, 0, 4), (0, 56, 4), (0, 56, 34), (0, 0, 34)], EDGE)
    for k in range(1, 7):
        s.line([(k*13, .1, 10), (k*13, .1, 28)], DETAIL)
        s.line([(.1, k*8, 10), (.1, k*8, 28)], DETAIL)
    s.face([(90, 0, 4), (90, 56, 4), (90, 56, 34), (90, 0, 34)], EDGE)
    for k in range(1, 7):
        s.line([(90.1, k*8, 10), (90.1, k*8, 28)], DETAIL)
    s.line([(0, 56, 4), (90, 56, 4)], EDGE)
    rbox(s, (0, 56, 0), (90, 0, 0), (0, 30, 0), (0, 0, 2.4), BOLD)
    deck = top(0, 56, 2.4)
    for k in range(1, 7):
        seg(s, deck, [(k*13, 6), (k*13, 24)], DETAIL)
