from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An open disc case shows the feature disc on one side and, lifted out of the booklet side, a bold bonus disc.'


def draw(s):
    b = slab(s, 0, 0, 0, 150, 96, 4, 4)
    t = b.top
    t.line([(75, 0), (75, 96)], DETAIL)
    t.rect(5, 5, 66, 86, 2, GUIDE)
    t.rect(79, 5, 66, 86, 2, GUIDE)
    s.disk(112, 48, 4, 30, 30, 1.6)
    tt = top(s, 0, 96, 5.6)
    tt.circle(112, 48, 22, GUIDE)
    tt.circle(112, 48, 8, DETAIL)
    tt.circle(112, 48, 3, EDGE)
    for k in range(4):
        tt.line([(10, 80 - k*7), (60, 80 - k*7)], GUIDE)
    s.disk(38, 48, 18, 30, 30, 1.6, BOLD)
    t2 = top(s, 0, 96, 19.6)
    t2.circle(38, 48, 22, DETAIL)
    t2.circle(38, 48, 8, DETAIL)
    t2.circle(38, 48, 3, BOLD)
    t2.glyph("plus", 38 + 15, 48 + 12, 3, BOLD)
