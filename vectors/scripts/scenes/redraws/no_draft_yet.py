from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A typewriter holds a blank sheet rolled into its platen, the keys at rest and nothing typed yet.'


def draw(s):
    a = radians(24)
    s.face([(0, 60, 0), (130, 60, 0), (130, 60, 18), (0, 60, 18)])
    s.face([(130, 0, 0), (130, 60, 0), (130, 60, 18), (130, 34, 30), (130, 0, 34)])
    kb = F(s, (0, 60, 18), (1, 0, 0), (0, -cos(a), sin(a)))
    kb.face([(0, 0), (130, 0), (130, 28), (0, 28)])
    for j in range(3, -1, -1):
        for i in range(10 - (j == 0)*4):
            x = 14 + i*11 + j*3 + (j == 0)*22
            k = kb.at(x, 4 + j*6, 0)
            k.raised(circ(0, 0, 2.4), 2)
    s.face([(0, 0, 34), (130, 0, 34), (130, 34, 30), (0, 34, 30)])
    s.tube([(-6, 16, 40), (136, 16, 40)], 7)
    sh = lean(s, 28, 16, 36, 12)
    sh.plate(rr(74, 74, .6), .6, BOLD)
    sh.line([(6, 64), (68, 64)], GUIDE, dashed=True)
    s.tube([(-6, 26, 40), (136, 26, 40)], 2) if False else None
    for x in (-10, 140):
        s.disk(x, 16, 36, 4, 4, 8) if False else None
