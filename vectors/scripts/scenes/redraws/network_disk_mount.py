from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A four-bay network storage box slides one drive out of its bay, a network cable plugged into its keyed port, under an upward mount arrow badge.'


def draw(s):
    b = block(s, 0, 0, 0, 96, 80, 62)
    f = b.front
    for i in range(4):
        if i == 2:
            continue
        f.rect(6 + i*22, 8, 18, 46, 1.5, EDGE)
        f.slots(10 + i*22, 14, 4, 30, 3)
        f.circle(15 + i*22, 50, 1.2, DETAIL)
    x = 6 + 2*22
    f.face([(x, 8), (x + 18, 8), (x + 18, 54), (x, 54)])
    d = block(s, x + 1, 80, 9, 16, 30, 44, BOLD)
    d.front.slots(4, 8, 4, 28, 3)
    d.front.circle(8, 40, 1.4, EDGE)
    b.side.rect(20, 20, 12, 9, 1, EDGE)
    b.side.slots(46, 10, 7, 40, 3.4)
    s.tube([(96, 54, 24), (124, 54, 24), (130, 54, 0)], 2)
    block(s, 96, 50, 20, 8, 8, 8)
    badge(s, "up", 86, 92, 80, 12)
