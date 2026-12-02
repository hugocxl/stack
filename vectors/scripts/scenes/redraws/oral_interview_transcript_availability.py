from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A ring binder lies open on an interview transcript whose lines alternate two speaker markers with time stamps, under a check badge.'


def draw(s):
    b = slab(s, 0, 0, 0, 150, 100, 3, 3)
    b.top.line([(75, 0), (75, 100)], DETAIL)
    for k in range(3):
        s.tube([(75 + 6*cos(radians(a)), 100 - 25 - k*25, 3 + 6*sin(radians(a))) for a in range(0, 181, 15)], 1.2)
    l = top(s, 4, 96, 3)
    lp = l.raised(rr(66, 92, 1), 1.2)
    lp.rules(6, 82, [50, 42, 54, 30, 48, 52, 40, 36, 50, 26], 7.5)
    r = top(s, 80, 96, 3)
    rp = r.raised(rr(66, 92, 1), 1.2, BOLD)
    for i in range(5):
        y = 80 - i*16
        if i % 2:
            rp.rect(5, y - 3, 6, 6, 1, EDGE)
        else:
            rp.circle(8, y, 3, EDGE)
        rp.circle(17, y, 2.4, DETAIL)
        rp.line([(17, y), (17, y + 1.6), (18.2, y)], DETAIL)
        rp.rules(23, y + 2, [36, 26 if i % 2 else 32], 5)
    badge(s, "check", 140, 20, 26, 11)
