from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A parcel collection box displays its last-pickup clock on a front plate, the bold hand at the cutoff, with a taped carton waiting beside it.'


def draw(s):
    b = block(s, 0, 0, 0, 70, 56, 104)
    f = b.front
    f.rect(6, 54, 58, 10, 2, EDGE)
    f.line([(12, 59), (58, 59)], DETAIL)
    f.rect(6, 6, 58, 42, 2, DETAIL)
    f.circle(35, 84, 14, EDGE)
    for k in range(12):
        a = radians(k*30)
        f.line([(35 + 11*cos(a), 84 + 11*sin(a)), (35 + 13*cos(a), 84 + 13*sin(a))], DETAIL)
    f.line([(35, 84), (35, 94)], EDGE)
    f.line([(35, 84), (35 + 8*cos(radians(-20)), 84 + 8*sin(radians(-20)))], BOLD)
    s.line([(0, 0, 104), (70, 0, 104)], DETAIL) if False else None
    c = block(s, 78, 34, 0, 44, 40, 30, BOLD)
    c.top.line([(22, 0), (22, 40)], DETAIL)
    c.front.line([(22, 30), (22, 22)], DETAIL)
    c.front.rect(4, 6, 14, 9, 1, DETAIL)
