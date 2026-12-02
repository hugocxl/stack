from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A bottle mockup stands beside its printed proof, which has just been stamped with a bold approval check by the rubber stamp resting next to it.'


def draw(s):
    from scenes.redraws._sf import turned
    p = top(s, 0, 90, 0)
    p.raised(rr(80, 90, 1), 1.2)
    pg = p.at(0, 0, 1.2)
    pg.rect(8, 40, 34, 42, 1.5, DETAIL)
    pg.line([(25, 46), (19, 50), (19, 66), (22, 72), (22, 78), (28, 78), (28, 72), (31, 66), (31, 50), (25, 46)], DETAIL)
    pg.rules(48, 78, [24, 18, 22], 6)
    pg.circle(56, 22, 13, BOLD)
    pg.line([(50, 22), (54.5, 17.5), (63, 27)], BOLD)
    turned(s, [(.5, 0), (14, 0), (15, 3), (15, 38), (13, 46), (7, 52), (6, 54), (6, 62), (7, 63), (7, 68), (.5, 68)], 20, -26, 0, EDGE, steps=3)
    s.ellipse(20, -26, 20, 15, 15, DETAIL, -40, 140)
    s.ellipse(20, -26, 34, 15, 15, DETAIL, -40, 140)
    block(s, 96, 20, 0, 26, 18, 10)
    turned(s, [(.5, 0), (4, 0), (3.4, 12), (6, 18), (6.4, 24), (4, 28), (.5, 29)], 109, 29, 10, EDGE, steps=3)
