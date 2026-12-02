from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A membership card is tucked under the ribbon of a wrapped gift box, beside its tied bow.'


def draw(s):
    b = block(s, 0, 0, 0, 78, 64, 44)
    for face, w in ((b.front, 78), (b.side, 64)):
        face.line([(w/2 - 4, 0), (w/2 - 4, 44)], DETAIL)
        face.line([(w/2 + 4, 0), (w/2 + 4, 44)], DETAIL)
    t = b.top
    for u in (35, 43):
        t.line([(u, 0), (u, 64)], DETAIL)
    for v in (28, 36):
        t.line([(0, v), (78, v)], DETAIL)
    c = t.at(4, 4, 0)
    c.raised(rr(50, 32, 3), 1.4, BOLD)
    cc = t.at(4, 4, 1.4)
    cc.rect(5, 15, 12, 12, 2.5, DETAIL)
    star(cc, 11, 21, 4, EDGE)
    cc.rules(22, 25, [22, 16], 5)
    cc.line([(5, 6), (44, 6)], GUIDE)
    cx, cy = 39, 32
    for k in (-1, 1):
        s.tube([(cx + k*(9 - 9*cos(radians(a))), cy, 45 + 6*sin(radians(a))) for a in range(0, 361, 12)], 1.3)
    s.disk(cx, cy, 44, 3, 3, 3.4)
