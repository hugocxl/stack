from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rbox, seg, side

DESCRIPTION = "The first domino in a row tips onto the next, the start of a chain of cause and effect."


def pips(s, at, d, h, n):
    seg(s, at, [(1.5, h/2), (d - 1.5, h/2)])
    spots = {1: [(.5, .5)], 2: [(.3, .3), (.7, .7)], 3: [(.3, .3), (.5, .5), (.7, .7)],
             4: [(.3, .3), (.7, .3), (.3, .7), (.7, .7)], 5: [(.3, .3), (.7, .3), (.5, .5), (.3, .7), (.7, .7)]}[n]
    for a, b in spots:
        circ(s, at, d*a, h/2 + 1 + b*(h/2 - 2), .9, EDGE, n=12)
        circ(s, at, d*(1 - a), (h/2 - 1) - b*(h/2 - 2), .9, EDGE, n=12)


def draw(s):
    blk(s, -16, -6, -3, 118, 26, 3, 2)
    d, h, t = 14, 28, 4
    for k in range(5, 0, -1):
        pass
    for k in range(6):
        x = k*17
        if k == 0:
            a = radians(28)
            ex = (t*cos(a), 0, -t*sin(a))
            ez = (h*sin(a), 0, h*cos(a))
            P = rbox(s, (x, 0, 0), ex, (0, d, 0), ez, BOLD)
            continue
        blk(s, x, 0, 0, t, d, h, .6)
        pips(s, side(x + t, d, 0), d, h, k)
