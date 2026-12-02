from scenes.redraws._s1 import BOLD, DETAIL, EDGE, card_flat, rr, seg, top

DESCRIPTION = "An old payment card lies cut in two while its replacement card rests on top of the pieces."


def draw(s):
    # The old card, cut across into two pieces that have drifted apart.
    a = [(0, 0), (30, 0), (24, 34), (0, 34)]
    b = [(33, 0), (58, 0), (58, 34), (27, 34)]
    for pts, dx, dy in ((a, 0, 0), (b, 6, 3)):
        foot = [(x + dx, y + dy) for x, y in pts]
        s.solid(foot, 0, 1.4)
        at = top(dx, dy, 1.4)
        seg(s, at, [(x, y) for x, y in pts] + [pts[0]], EDGE)
    seg(s, top(0, 0, 1.4), [(6, 25), (20, 25)])
    seg(s, top(6, 3, 1.4), [(36, 25), (50, 25)])
    rr(s, top(0, 0, 1.4), 6, 8, 9, 7, 1.5, DETAIL)
    card_flat(s, 22, 26, 4, 54, 34, BOLD)
