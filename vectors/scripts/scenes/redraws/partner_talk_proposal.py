from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A speaker's lectern carries a talk proposal on its slanted top beside a gooseneck microphone, the proposal outlined in bold."


def draw(s):
    b = block(s, 10, 10, 0, 70, 50, 90)
    b.front.rect(6, 6, 58, 74, 2, DETAIL)
    b.front.rect(20, 50, 30, 16, 1.5, EDGE)
    a = radians(22)
    t = F(s, (4, 66, 90), (1, 0, 0), (0, -cos(a), sin(a)))
    t.plate(rr(82, 60, 3), 4)
    p = t.at(10, 8, 0).raised(rr(46, 46, 1), 1, BOLD)
    p.rules(16, 44, [30, 20], 5)
    p.rect(16, 28, 10, 8, 1, DETAIL)
    p.rules(16, 24, [36, 30, 34], 5)
    s.tube([t.p(68, 50, 2), (72, 30, 116), (64, 34, 124)], 1.2)
    s.disk(64, 34, 122, 3, 3, 6)
