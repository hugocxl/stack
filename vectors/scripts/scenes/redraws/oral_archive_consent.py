from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desk microphone stands beside a signed release form stamped with a bold check.'


def draw(s):
    from scenes.redraws._sf import turned
    p = top(s, 30, 100, 0)
    pg = p.raised(rr(74, 96, 1), 1)
    pg.rules(8, 88, [40, 30], 6)
    pg.rules(8, 70, [58, 52, 58, 44, 56, 40], 6)
    pg.line([(8, 18), (34, 18)], DETAIL)
    pg.line([(10, 22), (14, 26), (18, 20), (22, 25), (27, 21), (32, 24)], EDGE)
    pg.circle(54, 20, 10, BOLD)
    pg.line([(49, 20), (53, 16), (60, 24)], BOLD)
    s.disk(0, 0, 0, 18, 18, 4)
    s.tube([(0, 0, 4), (0, 0, 40)], 2.2)
    s.tube([(0, 0, 40), (0, 6, 50)], 1.8)
    turned(s, [(.5, 0), (8, 0), (9, 4), (9, 22), (8, 26), (4, 29), (.5, 30)], 0, 6, 48, EDGE, steps=3)
    for k in range(4):
        s.ellipse(0, 6, 60 + k*4, 9, 9, DETAIL, -40, 140)
