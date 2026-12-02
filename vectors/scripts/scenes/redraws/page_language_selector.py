from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A tablet on a stand opens a language menu whose two rows show a Latin and a Japanese script sample, the selected one checked.'


def draw(s):
    slab(s, 10, -26, 0, 100, 26, 6, 4)
    f = lean(s, 0, 0, 4, 16)
    sc, (w, h) = phone(s, f, 120, 88, 4)
    sc.rect(0, h - 12, w, 12, 0, DETAIL)
    sc.rect(6, h - 10, 70, 7, 3, DETAIL)
    sc.rules(8, h - 24, [80, 60, 90, 50], 7)
    m = sc.raised(rr(56, 34, 3, w - 64, 18), 3, EDGE)
    x0 = w - 64
    m.rect(x0 + 3, 36, 50, 13, 2, BOLD)
    m.line([(x0 + 8, 42), (x0 + 11, 46), (x0 + 14, 38), (x0 + 17, 46), (x0 + 20, 38)], EDGE)
    m.line([(x0 + 22, 42), (x0 + 30, 42)], DETAIL)
    tick(m, x0 + 42, 39, 6, BOLD)
    gx = x0 + 9
    m.line([(gx - 2, 29), (gx + 6, 29)], EDGE)
    m.line([(gx + 2, 32), (gx + 2, 22)], EDGE)
    m.line([(gx - 2, 24), (gx + 6, 26)], EDGE)
    m.line([(gx + 10, 31), (gx + 16, 31), (gx + 13, 26), (gx + 16, 22)], EDGE)
    m.line([(x0 + 30, 27), (x0 + 38, 27)], DETAIL)
