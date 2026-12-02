from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A parking sign with a large P stands at the head of an empty painted bay with a wheel stop, its check light lit.'


def draw(s):
    b = slab(s, 0, 0, 0, 110, 110, 3, 4)
    t = b.top
    for x in (14, 80):
        t.line([(x, 8), (x, 100)], EDGE)
    t.line([(14, 100), (80, 100)], DETAIL)
    block(s, 28, 6, 3, 38, 8, 5)
    slab(s, 88, 2, 3, 14, 14, 3, 3)
    post(s, 95, 9, 6, 64, 2.4)
    f = front(s, 72, 12, 60)
    f.plate(rr(46, 56, 5), 4)
    f.rect(4, 4, 38, 48, 4, DETAIL)
    f.line([(15, 12), (15, 44), (25, 44)] + [(25 + 8*cos(radians(a)), 36 + 8*sin(radians(a))) for a in range(90, -91, -15)] + [(15, 28)], BOLD)
    cb = front(s, 112, 15, 112)
    cb.plate(circ(0, 0, 8), 2, BOLD)
    tick(cb, -4, -2.4, 8, BOLD)
