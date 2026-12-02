from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A metronome's pendulum swings to one side of its tapered body, its sliding weight set to the speaking pace."


def draw(s):
    block(s, -4, -4, 0, 58, 44, 6)
    b0, b1, h = (0, 0, 50, 36), (14, 10, 36, 24), 104
    s.face([(0, 36, 6), (50, 36, 6), (36, 24, 6 + h), (14, 24, 6 + h)])
    s.face([(50, 0, 6), (50, 36, 6), (36, 24, 6 + h), (36, 10, 6 + h)])
    s.face([(14, 10, 6 + h), (36, 10, 6 + h), (36, 24, 6 + h), (14, 24, 6 + h)])
    fr = F(s, (0, 36, 6), (1, 0, 0), (0, -12, h))
    dy, dz = -12/(h**2 + 144)**.5, h/(h**2 + 144)**.5
    L = (h**2 + 144)**.5
    fr.loop([(10, 6), (40, 6), (33, 70), (17, 70)], GUIDE)
    for k in range(9):
        v = 20 + k*6
        fr.line([(19 + (v - 20)*.02, v), (22, v)], DETAIL)
    piv = (25, 14)
    ang = radians(18)
    tip = (piv[0] + 86*sin(ang), piv[1] + 86*cos(ang))
    s.tube([fr.p(*piv, 2), fr.p(*tip, 2)], 1, BOLD)
    wx, wy = piv[0] + 54*sin(ang), piv[1] + 54*cos(ang)
    w = fr.at(wx, wy, 2)
    w.plate([(-6, -4), (6, -4), (4, 4), (-4, 4)], 3, BOLD)
    fr.at(0, 0, .5).circle(*piv, 2.4, EDGE)
