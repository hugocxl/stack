from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A large house key with an owner tag drops into an open deed box, a bold arrow leading it in across the desk.'


def draw(s):
    close = tray(s, 0, 0, 0, 90, 64, 30)
    fd = front(s, 8, 20, 2)
    fd.plate(rr(70, 34, 1), 1.4)
    fd.rules(6, 26, [30, 20], 5)
    close()
    lid = lean(s, 0, 0, 30, 26)
    lid.plate(rr(90, 64, 2), 3)
    lid.rect(30, 26, 30, 12, 1.5, DETAIL)
    b = front(s, 0, 64, 0)
    b.rect(38, 18, 14, 6, 1, EDGE)
    k = top(s, 96, 80, 0)
    kt = k.raised(circ(12, 12, 12), 3, BOLD)
    kt.circle(12, 12, 5, BOLD)
    kt.raised([(22, 9), (66, 9), (66, 4), (60, 4), (60, 1), (54, 1), (54, 4), (48, 4), (48, 9), (66, 9), (66, 15), (22, 15)], .01, BOLD) if False else None
    k2 = k.at(0, 0, 0).raised([(23, 9), (70, 9), (70, 2), (64, 2), (64, -2), (58, -2), (58, 2), (52, 2), (52, 9), (70, 9), (70, 15), (23, 15)][:1] + [(70, 9), (70, 15), (23, 15)], 3, BOLD) if False else None
    k.raised([(23, 9), (52, 9), (52, 2), (58, 2), (58, 5), (64, 5), (64, 2), (70, 2), (70, 15), (23, 15)], 3, BOLD)
    tg = top(s, 76, 104, 0)
    tg.raised([(0, 0), (18, 0), (22, 6), (18, 12), (0, 12)], 1).circle(18, 6, 1.4, DETAIL)
    s.line([(94, 96, 3), (88, 98, 1)], DETAIL)
    from scenes.redraws._kit import arrow
    arrow(s, [(150, 50, 0), (110, 50, 0), (96, 40, 0)], BOLD, 6)
