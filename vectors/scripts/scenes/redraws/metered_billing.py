from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A usage meter prints an itemised bill from the slot in its top, its dial needle resting at the metered amount.'


def draw(s):
    b = block(s, 0, 0, 0, 80, 40, 56)
    b.top.rect(12, 18, 56, 5, 1, EDGE)
    w = b.front.at(40, 26)
    w.raised(circ(0, 0, 18), 2.6)
    g = w.at(0, 0, 2.6)
    g.circle(0, 0, 14, DETAIL, 200, 340) if False else None
    g.line([(14*cos(radians(a)), 14*sin(radians(a)) - 3) for a in range(20, 161, 10)], DETAIL)
    for a in range(20, 161, 20):
        g.line([(14*cos(radians(a)), 14*sin(radians(a)) - 3), (11*cos(radians(a)), 11*sin(radians(a)) - 3)], DETAIL)
    g.line([(0, -3), (8*cos(radians(55)), 8*sin(radians(55)) - 3)], BOLD)
    g.circle(0, -3, 1.5, EDGE)
    b.front.slots(8, 4, 6, 4, 3)
    p = front(s, 14, 20, 56)
    p.plate(rr(52, 62, 1), .8, BOLD)
    p.rules(6, 54, [24, 16], 5)
    for i in range(4):
        p.line([(6, 38 - i*6), (30, 38 - i*6)], DETAIL)
        p.line([(38, 38 - i*6), (46, 38 - i*6)], DETAIL)
    p.line([(6, 12), (46, 12)], EDGE)
    p.line([(36, 7), (46, 7)], BOLD)
