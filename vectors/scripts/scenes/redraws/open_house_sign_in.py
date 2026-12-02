from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A guest book lies open on a sign-in lectern, a house emblem on its left page and a ruled list of signatures on the right, its pen on a chain.'


def draw(s):
    slab(s, 10, 14, 0, 50, 40, 4, 4)
    post(s, 35, 34, 4, 70, 3)
    a = radians(20)
    top_ = F(s, (0, 74, 72), (1, 0, 0), (0, -cos(a), sin(a)))
    top_.plate(rr(70, 60, 3), 4)
    b = top_.at(4, 6, 0)
    b.raised(rr(62, 48, 1), 2)
    pg = b.at(0, 0, 2)
    pg.line([(31, 0), (31, 48)], DETAIL)
    pg.rect(6, 22, 18, 18, 1, DETAIL)
    house_mark(pg, 9, 25, 12, BOLD)
    for k in range(6):
        pg.line([(36, 42 - k*7), (58, 42 - k*7)], DETAIL)
    pg.line([(36, 42), (39, 45), (42, 41), (46, 44), (50, 42)], EDGE)
    s.tube([b.p(50, 10, 3), b.p(66, 0, 3)], 1.3, BOLD)
