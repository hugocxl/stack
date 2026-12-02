from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A team kanban board stands on its feet with sticky-note tasks in three columns, a new note with an assignee portrait just pinned at the top.'


def draw(s):
    for x in (10, 130):
        slab(s, x - 10, -12, 0, 20, 24, 3, 3)
        post(s, x, 0, 3, 30, 1.8)
    f = front(s, 0, 2, 30)
    f.plate(rr(140, 88, 3), 4)
    f.rect(4, 4, 132, 80, 2, DETAIL)
    for x in (48, 92):
        f.line([(x, 8), (x, 80)], DETAIL)
    for c, n in ((0, 3), (1, 2), (2, 1)):
        for k in range(n):
            g = f.at(10 + c*44, 54 - k*20)
            g.raised(rr(26, 16, 1), .8)
            g.at(0, 0, .8).rules(4, 11, [16, 10], 4.5)
    g = f.at(56, 56)
    g.raised(rr(28, 22, 1), 1.4, BOLD)
    gg = g.at(0, 0, 1.4)
    avatar(gg, 8, 5, 10, EDGE)
    gg.rules(14, 15, [10, 7], 4.5)
    s.disk(70, 26, 78, 2.4, 2.4, 2.4, BOLD) if False else None
    gg.circle(14, 20, 1.6, BOLD)
