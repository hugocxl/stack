from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A museum touch lectern slopes its top panel toward the visitor, a raised spiral fossil above a strip of raised Braille dots.'


def draw(s):
    b = block(s, 10, 10, 0, 70, 50, 70)
    b.front.rect(6, 6, 58, 58, 2, GUIDE)
    a = radians(28)
    t = F(s, (0, 76, 70), (1, 0, 0), (0, -cos(a), sin(a)))
    t.plate(rr(90, 76, 4), 5)
    t.rect(5, 5, 80, 66, 3, DETAIL)
    fo = t.raised(circ(45, 44, 20), 4, BOLD)
    pts = [(45 + (1.2 + 1.5*th)*cos(th), 44 + (1.2 + 1.5*th)*sin(th)) for th in [i*.2 for i in range(0, 62)]]
    fo.line(pts, BOLD)
    for i in range(6):
        for j in range(3):
            if (i*3 + j) % 4 != 1:
                t.at(0, 0, 0).circle(22 + i*5 + (j % 2)*1.6, 12 + j*2.6, .9, EDGE)
    t.line([(56, 14), (76, 14)], DETAIL)
