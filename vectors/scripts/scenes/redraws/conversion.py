from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, leg, top, turned

DESCRIPTION = "Tokens pour into a hopper on legs that funnels them down to a single coin dropping into a cup below."


def draw(s):
    for x, y in ((-18, -18), (18, -18), (-18, 18), (18, 18)):
        if (x, y) != (18, 18):
            leg(s, x, y, 0, 72, 1.6)
    turned(s, [(4, 0), (4, 6), (12, 14), (30, 30), (32, 32)], 0, 0, 48)
    s.ellipse(0, 0, 80, 32, 32, EDGE)
    k = .7071
    for sg in (1, -1):
        s.line([(sg*32*k, -sg*32*k, 80), (sg*30*k, -sg*30*k, 78), (sg*12*k, -sg*12*k, 62), (sg*4*k, -sg*4*k, 54), (sg*4*k, -sg*4*k, 48)], EDGE)
    s.ellipse(0, 0, 80, 28, 28, DETAIL)
    for x, y in ((-10, -6), (6, -12), (10, 4), (-4, 8)):
        cyl(s, x, y, 72, 5, 2.4)
    s.tube([(0, 0, 48), (0, 0, 36)], 2.4, EDGE)
    s.ellipse(0, 0, 36, 2.4, 2.4, DETAIL)
    leg(s, 18, 18, 0, 72, 1.6)
    cyl(s, 0, 0, 26, 3.6, 1.6, BOLD)
    turned(s, [(8, 0), (9, 14)], 0, 0, 0)
    s.ellipse(0, 0, 14, 9, 9, EDGE)
