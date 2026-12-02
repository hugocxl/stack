from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A code chest stands with its lid thrown open and angle brackets on its front, its padlock hanging unlocked from the hasp.'


def draw(s):
    b = block(s, 0, 0, 0, 110, 60, 50)
    for x in (8, 94):
        b.front.rect(x, 0, 8, 50, 0, DETAIL)
    b.front.line([(38, 16), (30, 25), (38, 34)], BOLD)
    b.front.line([(72, 16), (80, 25), (72, 34)], BOLD)
    b.front.line([(58, 14), (52, 36)], BOLD)
    lid = lean(s, 0, 0, 50, 34)
    lid.plate(rr(110, 34, 2), 6)
    for x in (8, 94):
        lid.rect(x, 0, 8, 34, 0, DETAIL)
    for k in range(4):
        s.line([(10 + k*24, 12, 50), (24 + k*24, 46, 50)], GUIDE)
    b.front.rect(49, 40, 12, 10, 1, EDGE)
    pf = front(s, 47, 62, 14)
    pf.plate(rr(16, 14, 3), 5)
    pf.circle(8, 8, 1.6, DETAIL)
    pf.line([(8, 7), (8, 4)], DETAIL)
    s.tube([(51, 59.5, 28)] + [(55 + 4*cos(radians(a)), 59.5, 34 + 4*sin(radians(a))) for a in range(180, -1, -15)] + [(59, 59.5, 30)], 1.2, BOLD)
