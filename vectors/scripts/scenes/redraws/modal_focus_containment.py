from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desktop display dims its page behind a raised modal dialog, where a bold looping arrow cycles focus between its two buttons.'


def draw(s):
    sc, (w, h) = monitor(s, 0, 0, 0, 132, 84)
    for i in range(6):
        sc.line([(8, h - 10 - i*11), (w - 8, h - 10 - i*11)], GUIDE)
    m = sc.raised(rr(80, 52, 4, 26, 14), 3, EDGE)
    m.rect(26, 56, 80, 10, 0, DETAIL)
    m.rules(34, 54, [48, 36], 6)
    m.rect(36, 20, 26, 10, 2.5, EDGE)
    m.rect(70, 20, 26, 10, 2.5, EDGE)
    pts = [(49 + 34*cos(radians(a))*.95, 25 + 13*sin(radians(a))) for a in range(200, 340, 8)]
    m.line([(66 + 32*cos(radians(a)), 25 + 12*sin(radians(a))) for a in range(150, 420, 8)], BOLD)
    a = radians(420)
    tip = (66 + 32*cos(a), 25 + 12*sin(a))
    m.line([(tip[0] - 4, tip[1] + 3.5), tip, (tip[0] - 5, tip[1] - 2.5)], BOLD)
    del pts
