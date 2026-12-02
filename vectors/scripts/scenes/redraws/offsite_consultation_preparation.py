from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An open briefcase holds a client folder marked with a small house and a checklist of three ticked preparation lines.'


def draw(s):
    b = slab(s, 0, 0, 0, 120, 80, 18, 5)
    lid = lean(s, 0, 0, 18, 12)
    lid.plate(rr(120, 70, 5), 6)
    lid.rect(8, 8, 104, 54, 3, GUIDE)
    lid.rect(20, 40, 34, 16, 1, DETAIL)
    t = b.top
    t.rect(4, 4, 112, 72, 3, EDGE)
    fd = t.at(10, 10, 0).raised(rr(46, 60, 1), 1.6)
    fd.rect(6, 42, 12, 12, 1.5, DETAIL)
    house_mark(fd, 8, 44, 8, EDGE)
    fd.rules(22, 50, [16, 12], 5)
    cl = t.at(62, 8, 0).raised(rr(46, 62, 1), 1.6, BOLD)
    for i in range(3):
        checkbox(cl, 6, 44 - i*14, 7, True, EDGE, BOLD)
        cl.line([(16, 47.5 - i*14), (38, 47.5 - i*14)], DETAIL)
    b.front.rect(52, 6, 16, 6, 2, EDGE)
    for x in (30, 90):
        b.front.rect(x - 4, 12, 8, 4, 1, DETAIL)
