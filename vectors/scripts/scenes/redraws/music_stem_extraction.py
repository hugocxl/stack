from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A three-channel mixer splits one incoming cable into separate stems, each strip with its own meter, knobs and a fader set at a different level.'


def draw(s):
    b = slab(s, 0, 0, 0, 120, 110, 10, 5)
    a = radians(12)
    t = F(s, (0, 110, 10), (1, 0, 0), (0, -cos(a), sin(a)))
    t.plate(rr(120, 110, 5), 3)
    for i in range(3):
        x = 18 + i*34
        ink = BOLD if i == 1 else EDGE
        for j in range(3):
            t.at(x + 10, 92 - j*12).raised(circ(0, 0, 4), 2.4).line([(0, 0), (0, 3)], DETAIL)
        t.rect(x - 4, 10, 6, 52, 2, DETAIL)
        for k in range(7):
            t.line([(x + 6, 14 + k*7), (x + 10, 14 + k*7)], GUIDE)
        lv = (26, 44, 18)[i]
        t.raised(rr(14, 6, 1.5, x - 8, lv), 3, ink)
        for k in range(6):
            t.rect(x + 16, 14 + k*7, 4, 5, .8, ink if k < (3, 5, 2)[i] else GUIDE)
    s.tube([(30, 0, 6), (30, -24, 6)], 2.4)
