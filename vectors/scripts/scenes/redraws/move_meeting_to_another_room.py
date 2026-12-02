from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A corridor wall has two meeting-room doors, and a bold floor arrow leads from the closed one to the other, which stands open.'


def draw(s):
    w = block(s, 0, 0, 0, 170, 8, 84)
    f = w.front
    for x in (14, 104):
        f.rect(x, 0, 40, 66, 0, EDGE)
        f.rect(x + 8, 70, 24, 8, 1.5, DETAIL)
    f.circle(48, 33, 1.6, DETAIL)
    f.rect(18, 4, 32, 58, 0, GUIDE)
    f.face([(104, 0), (144, 0), (144, 66), (104, 66)])
    f.line([(104, 0), (104, 66), (144, 66), (144, 0)], BOLD)
    lf = F(s, (104, 44, 0), (0, -1, 0), (0, 0, 1))
    lf.plate(rr(36, 66, .5), 2.4, EDGE)
    lf.circle(31, 33, 1.6, DETAIL)
    from scenes.redraws._kit import arrow
    arrow(s, [(34, 26, 0), (70, 26, 0), (118, 26, 0)], BOLD, 7)
